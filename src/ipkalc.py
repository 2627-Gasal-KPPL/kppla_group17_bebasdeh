import json
import os
import shutil
import traceback
from datetime import datetime
from decimal import Decimal, InvalidOperation, ROUND_CEILING, ROUND_HALF_UP,ROUND_FLOOR
from pathlib import Path

# ==================================================
# KONSTANTA
# ==================================================

BOBOT = {
    "A": Decimal("4"),
    "AB": Decimal("3.5"),
    "B": Decimal("3"),
    "BC": Decimal("2.5"),
    "C": Decimal("2"),
    "D": Decimal("1"),
    "E": Decimal("0")
}

SEMESTER_MIN = 1
SEMESTER_MAX = 14

SKS_MIN = 1
SKS_MAX = 6


SKS_RENCANA_MIN = 1
SKS_RENCANA_MAX = 24

SKS_LULUS_DEFAULT = 144
SKS_LULUS_MAX = 200

FOLDER = Path(__file__).parent
FILE_DATA = FOLDER / "nilai.json"
FILE_LOG = FOLDER / "error.log"

KONTAK_PENGEMBANG = "5025251072@student.its.ac.id"

TEKS_MENU = """
=== IPKalc ===
1. Tambah mata kuliah
2. Lihat daftar
3. Ubah mata kuliah
4. Hapus mata kuliah
5. Hitung IPS
6. Hitung IPK
7. Simulasi target IPK
0. Keluar
"""

# Keadaan yang perlu diingat selama app berjalan.
# file_rusak = True: nilai.json tidak bisa dibaca sama sekali, jadi seluruh file dicadangkan dulu sebelum ditimpa.
# data_rusak: data yang dilewati saat dimuat. Hanya data ini yang dicadangkan ke nilai_rusak.json.
keadaan = {"file_rusak": False, "data_rusak": []}

# Untuk membuat kode error unik kalau ada beberapa error di detik yang sama.
jumlah_kode = {}


class Batal(Exception):
    """Dilempar saat user menekan Enter kosong untuk membatalkan."""


# ==================================================
# FUNGSI INPUT
# ==================================================

def tanya(pertanyaan):
    """Tanya satu baris teks. Enter kosong (atau hanya spasi) = batal."""
    jawaban = input(pertanyaan).strip()
    if jawaban == "":
        raise Batal
    return jawaban


def tanya_int(pertanyaan, minimal, maksimal):
    """Tanya bilangan bulat antara minimal dan maksimal. Salah = tanya lagi."""
    while True:
        teks = tanya(pertanyaan)
        try:
            angka = int(teks)
        except ValueError:
            print("  Harus berupa angka bulat")
            continue
        if minimal <= angka <= maksimal:
            return angka
        print(f"  Harus antara {minimal} dan {maksimal}")


def tanya_target(pertanyaan):
    while True:
        teks = tanya(pertanyaan).replace(",", ".")
        try:
            angka = Decimal(teks)
        except InvalidOperation:
            print("  Harus berupa angka, contoh: 3.50")
            continue
        # is_finite() menolak "nan" dan "inf" yang juga dianggap angka oleh Decimal
        if not angka.is_finite():
            print("  Harus berupa angka, contoh: 3.50")
        elif not 0 <= angka <= 4:
            print("  Harus antara 0 dan 4")
        else:
            return angka


def tanya_nilai(pertanyaan):
    """Tanya nilai huruf. Huruf kecil diterima dan disimpan sebagai huruf besar."""
    while True:
        nilai = tanya(pertanyaan).upper()
        if nilai in BOBOT:
            return nilai
        print("  Nilai harus salah satu dari: " + ", ".join(BOBOT))


def tanya_ya_tidak(pertanyaan):
    """Tanya y/n. True untuk y. Enter kosong dianggap n (batal, data tetap)."""
    while True:
        jawaban = input(pertanyaan).strip().lower()
        if jawaban == "y":
            return True
        if jawaban in ("n", ""):
            return False
        print("  Ketik y atau n")


def tanya_atau_tetap(fungsi_tanya, *argumen):
    """Dipakai di menu Ubah: Enter kosong berarti "tidak diubah" (None), bukan batal."""
    try:
        return fungsi_tanya(*argumen)
    except Batal:
        return None


# ==================================================
# FUNGSI BANTU
# ==================================================

def urutkan(data):
    """Urutkan per semester, lalu id dari kecil ke besar.
    Karena id naik sesuai urutan input, ini sama dengan urutan pencatatan."""
    return sorted(data, key=lambda m: (m["semester"], m["id"]))


def rapikan_nama(teks):
    """Buang spasi berlebih: '  Kalkulus   1 ' -> 'Kalkulus 1'."""
    return " ".join(teks.split())



def dua_desimal(angka):
    """Bulatkan biasa ke 2 desimal untuk ditampilkan (3.125 -> 3.13)."""
    return angka.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)

def cari_duplikat(data, semester, nama, kecuali=None):
    """Cari matkul lain dengan nama sama di semester yang sama.
    Huruf besar/kecil dan spasi berlebih diabaikan.
    kecuali = id matkul yang sedang diubah (dipakai menu ubah)."""
    kunci = rapikan_nama(nama).casefold()
    for m in data:
        if (m["id"] != kecuali and m["semester"] == semester
                and rapikan_nama(m["nama"]).casefold() == kunci):
            return m
    return None


def nomor_dari(data, id_matkul):
    """Nomor urut (mulai dari 1) matkul dengan id tertentu di tabel saat ini.
    Nomor ini yang dilihat user; id tidak pernah ditampilkan."""
    for nomor, m in enumerate(urutkan(data), start=1):
        if m["id"] == id_matkul:
            return nomor
    return None


def cetak_tabel(data, semester=None):
    """Tampilkan tabel. Kalau semester diisi, hanya semester itu yang tampil,
    tapi nomornya tetap nomor dari tabel lengkap, supaya sama dengan nomor
    yang dipakai di menu ubah dan hapus."""
    baris = [(no, m) for no, m in enumerate(urutkan(data), start=1)
             if semester is None or m["semester"] == semester]
    lebar = max([len("Mata Kuliah")] + [len(m["nama"]) for _, m in baris])
    print(f"{'No':>2}  {'Smt':>3}  {'Mata Kuliah':<{lebar}}  {'SKS':>3}  Nilai")
    for no, m in baris:
        print(f"{no:>2}  {m['semester']:>3}  {m['nama']:<{lebar}}  {m['sks']:>3}  {m['nilai']}")
    print(f"Total: {len(baris)} matkul, {sum(m['sks'] for _, m in baris)} SKS")


def pilih_matkul(data):
    """Tanya nomor matkul sesuai tabel yang baru ditampilkan."""
    tabel = urutkan(data)
    while True:
        teks = tanya("Nomor matkul: ")
        try:
            nomor = int(teks)
        except ValueError:
            print("  Harus berupa angka bulat")
            continue
        if 1 <= nomor <= len(tabel):
            return tabel[nomor - 1]
        print(f"  Matkul nomor {nomor} tidak ditemukan")


def cek_data_kosong(data):
    """Kalau belum ada mata kuliah, beri tahu user lalu kembalikan True."""
    if not data:
        print("Belum ada mata kuliah. Tambahkan dulu lewat menu 1.")
        return True
    return False


# ==================================================
# FUNGSI FITUR
# ==================================================

def menu_tambah(data):
    """Menu 1 / UC-01: tambah mata kuliah (R1, R7)."""
    print("\n-- Tambah Mata Kuliah --  (Enter kosong = batal)")
    semester = tanya_int(f"Semester ({SEMESTER_MIN}-{SEMESTER_MAX}): ",
                         SEMESTER_MIN, SEMESTER_MAX)
    while True:
        nama = rapikan_nama(tanya("Nama mata kuliah: "))
        ganda = cari_duplikat(data, semester, nama)
        if ganda is None:
            break
        print(f"  {ganda['nama']} sudah ada di semester {semester}")
    sks = tanya_int(f"SKS ({SKS_MIN}-{SKS_MAX}): ", SKS_MIN, SKS_MAX)
    nilai = tanya_nilai("Nilai (A/AB/B/BC/C/D/E): ")

    # id baru = id terbesar + 1 (default=0 supaya tidak error saat data kosong)
    id_baru = max((m["id"] for m in data), default=0) + 1
    baru = {"id": id_baru, "semester": semester, "nama": nama, "sks": sks, "nilai": nilai}

    # Simpan dulu. Data di memori baru ditambah kalau penyimpanan berhasil
    if not simpan_data(data + [baru]):
        return
    data.append(baru)

    # Nomor yang dilihat user = posisi di tabel (urut semester, lalu id), bukan id
    tabel = sorted(data, key=lambda m: (m["semester"], m["id"]))
    nomor = tabel.index(baru) + 1
    print(f"Matkul {nomor} ditambahkan: {nama} (semester {semester}, {sks} SKS, {nilai})")


def menu_lihat(data):
    """Menu 2 / UC-02: lihat daftar mata kuliah (R2)."""
    if cek_data_kosong(data):
        return
    print("\n-- Lihat Daftar --")
    try:
        semester = tanya_int(f"Semester ({SEMESTER_MIN}-{SEMESTER_MAX}, Enter = semua): ",
                             SEMESTER_MIN, SEMESTER_MAX)
    except Batal:  # di sini Enter kosong artinya "tampilkan semua"
        cetak_tabel(data)
        return
    if not any(m["semester"] == semester for m in data):
        print(f"Tidak ada mata kuliah di semester {semester}")
        return
    cetak_tabel(data, semester)


def menu_ubah(data):
    if cek_data_kosong(data):
        return
    print("\n-- Ubah Mata Kuliah --  (Enter kosong = batal)")
    cetak_tabel(data)
    lama = pilih_matkul(data)


    print("Isi data baru. Enter kosong = isi lama dipakai.")
    semester = tanya_atau_tetap(tanya_int, f"Semester ({SEMESTER_MIN}-{SEMESTER_MAX}) "
                                f"[{lama['semester']}]: ", SEMESTER_MIN, SEMESTER_MAX)
    nama = tanya_atau_tetap(tanya, f"Nama mata kuliah [{lama['nama']}]: ")
    sks = tanya_atau_tetap(tanya_int, f"SKS ({SKS_MIN}-{SKS_MAX}) [{lama['sks']}]: ",
                           SKS_MIN, SKS_MAX)
    nilai = tanya_atau_tetap(tanya_nilai, f"Nilai (A/AB/B/BC/C/D/E) [{lama['nilai']}]: ")

    baru = {
        "id": lama["id"],  # primary key tidak ikut berubah
        "semester": lama["semester"] if semester is None else semester,
        "nama": lama["nama"] if nama is None else rapikan_nama(nama),
        "sks": lama["sks"] if sks is None else sks,
        "nilai": lama["nilai"] if nilai is None else nilai,
    }
    label = {"semester": "Semester", "nama": "Nama", "sks": "SKS", "nilai": "Nilai"}
    perubahan = [f"{label[k]} {lama[k]} -> {baru[k]}" for k in label if baru[k] != lama[k]]
    if not perubahan:
        print("Tidak ada perubahan.")
        return

    ganda = cari_duplikat(data, baru["semester"], baru["nama"], kecuali=lama["id"])
    if ganda is not None:
        print(f"Gagal: {ganda['nama']} sudah ada di semester {baru['semester']}. "
              "Tidak ada yang diubah.")
        return

    for baris in perubahan:
        print(f"Perubahan: {baris}")
    if not tanya_ya_tidak("Simpan perubahan? (y/n): "):
        print("Batal mengubah.")
        return
    # Cari berdasarkan id (primary key), lalu ganti isinya
    data_baru = [baru if m["id"] == lama["id"] else m for m in data]
    if terapkan(data, data_baru):
        print(f"Matkul {nomor_dari(data, lama['id'])} diubah: {baru['nama']} "
              f"(semester {baru['semester']}, {baru['sks']} SKS, {baru['nilai']})")



def menu_hapus(data):
    """Menu 4 / UC-03: hapus mata kuliah (R3, R7)."""
    if cek_data_kosong(data):
        return
    print("\n-- Hapus Mata Kuliah --  (Enter kosong = batal)")
    cetak_tabel(data)
    matkul = pilih_matkul(data)
    nomor = nomor_dari(data, matkul["id"])  # dicatat sebelum dihapus
    if not tanya_ya_tidak(f"Yakin hapus '{matkul['nama']}'? (y/n): "):
        print("Batal menghapus.")
        return
    if terapkan(data, [m for m in data if m["id"] != matkul["id"]]):
        print(f"Matkul {nomor} dihapus: {matkul['nama']}")


def hitung_ip(daftar):
    """IP = total (SKS x bobot) / total SKS.
    Mengembalikan (ip, total_sks, total_poin), atau None kalau daftar kosong
    (supaya tidak terjadi pembagian dengan nol)."""
    total_sks = sum(m["sks"] for m in daftar)
    if total_sks == 0:
        return None
    total_poin = sum(m["sks"] * BOBOT[m["nilai"]] for m in daftar)
    return total_poin / total_sks, total_sks, total_poin


def menu_ips(data):
    if cek_data_kosong(data):
        return
    print("\n-- Hitung IPS --  (Enter kosong = batal)")
    semester = tanya_int(f"Semester ({SEMESTER_MIN}-{SEMESTER_MAX}): ", SEMESTER_MIN, SEMESTER_MAX)
    hasil = hitung_ip([m for m in data if m["semester"] == semester])
    if hasil is None:
        print(f"Tidak ada data di semester {semester}")
        return
    ips, total_sks, _ = hasil
    print(f"IPS semester {semester}: {dua_desimal(ips)} ({total_sks} SKS)")


def menu_ipk(data):
    if cek_data_kosong(data):
        return
    ipk, total_sks, _ = hitung_ip(data)
    jumlah_smt = len({m["semester"] for m in data})
    print(f"IPK: {dua_desimal(ipk)} ({total_sks} SKS dari {jumlah_smt} semester)")


def kombinasi_nilai(poin_butuh, sks_depan, maksimal=3):
    """Contoh kombinasi nilai yang cukup untuk mencapai poin_butuh dalam sks_depan SKS.
    Bentuknya selalu A + satu huruf lain. Dari huruf lain: x = SKS yang harus A,
    dihitung dari 4x + bobot*(sks_depan - x) >= poin_butuh, x dibulatkan ke atas."""
    hasil = []
    for huruf in ["AB", "B", "BC", "C", "D", "E"]:
        bobot = BOBOT[huruf]
        x = ((poin_butuh - sks_depan * bobot) / (BOBOT["A"] - bobot)).to_integral_value(rounding=ROUND_CEILING)
        x = max(int(x), 0)
        if x == 0:
            teks = f"{sks_depan} SKS {huruf}"
        elif x >= sks_depan:
            teks = f"{sks_depan} SKS A"
        else:
            teks = f"{x} SKS A + {sks_depan - x} SKS {huruf}"
        if teks not in hasil:
            hasil.append(teks)
        if len(hasil) == maksimal:
            break
    return hasil

def tampilkan_target(target, sks_sekarang, poin_sekarang, sks_depan, satu_semester):
    """Hitung dan tampilkan hasil simulasi. sks_depan = SKS yang masih akan diambil."""
    # Poin yang masih dibutuhkan supaya IPK akhir >= target (semua Decimal, tanpa pembulatan)
    poin_butuh = target * (sks_sekarang + sks_depan) - poin_sekarang
    ips_min = poin_butuh / sks_depan
    # Dibulatkan KE ATAS karena ini batas bawah (3.735 -> 3.74, bukan 3.73)
    tampil = ips_min.quantize(Decimal("0.01"), rounding=ROUND_CEILING)

    if ips_min > 4:
        # IPK tertinggi yang mungkin = semua SKS ke depan mendapat A (bobot 4).
        # Dibulatkan KE BAWAH supaya tidak menjanjikan lebih dari yang bisa dicapai.
        ipk_maks = ((poin_sekarang + 4 * sks_depan) / (sks_sekarang + sks_depan)).quantize(
            Decimal("0.01"), rounding=ROUND_FLOOR)
        print(f"Target tidak bisa dicapai: butuh IPS {tampil}, padahal maksimal 4.00.")
        print(f"IPK tertinggi yang bisa dicapai dengan {sks_depan} SKS: {ipk_maks} (jika semua nilai A).")
        return
    if ips_min <= 0:
        print("Target sudah pasti tercapai, berapa pun nilai yang didapat nanti.")
        return
    if satu_semester:
        print(f"Butuh IPS minimal {tampil} (semester depan, {sks_depan} SKS), "
              f"minimal harus {huruf_minimal(ips_min)}")
    else:
        print(f"Butuh rata-rata IPS minimal {tampil} dari sisa {sks_depan} SKS sampai lulus.")
    print("Contoh kombinasi nilai yang cukup:")
    for baris in kombinasi_nilai(poin_butuh, sks_depan):
        print(f"  - {baris}")


def menu_target(data):
    """Menu 7 / UC-06: simulasi target IPK (R6). Dua mode: semester depan atau sampai lulus."""
    if cek_data_kosong(data):
        return
    ipk, sks_sekarang, poin_sekarang = hitung_ip(data)

    print("\n-- Simulasi Target IPK --  (Enter kosong = batal)")
    print(f"IPK sekarang: {dua_desimal(ipk)} ({sks_sekarang} SKS)")
    print("1. Target semester depan")
    print("2. Target sampai lulus")
    mode = tanya_int("Pilih (1/2): ", 1, 2)
    target = tanya_target("Target IPK (0-4): ")

    if mode == 1:
        sks_depan = tanya_int(f"SKS semester depan ({SKS_RENCANA_MIN}-{SKS_RENCANA_MAX}): ",
                              SKS_RENCANA_MIN, SKS_RENCANA_MAX)
    else:
        try:
            total_lulus = tanya_int(f"Total SKS untuk lulus (1-{SKS_LULUS_MAX}) [{SKS_LULUS_DEFAULT}]: ",
                                    1, SKS_LULUS_MAX)
        except Batal:  # Enter kosong = pakai nilai bawaan
            total_lulus = SKS_LULUS_DEFAULT
        sks_depan = total_lulus - sks_sekarang
        if sks_depan <= 0:
            print(f"SKS kamu ({sks_sekarang}) sudah mencapai total SKS lulus ({total_lulus}).")
            return
    tampilkan_target(target, sks_sekarang, poin_sekarang, sks_depan, mode == 1)


def huruf_minimal(ips_min):
    """Huruf dengan bobot terkecil yang masih >= ips_min."""
    for huruf, bobot in sorted(BOBOT.items(), key=lambda x: x[1]):
        if bobot >= ips_min:
            return huruf
    return None


# ==================================================
# VALIDASI DAN PENYIMPANAN DATA
# ==================================================

def matkul_valid(m):
    """Cek apakah satu data matkul dari file isinya benar.
    'type(x) is int' dipakai supaya true/false di JSON tidak dianggap angka."""
    return (
        isinstance(m, dict)
        and type(m.get("id")) is int and m["id"] >= 1
        and type(m.get("semester")) is int and SEMESTER_MIN <= m["semester"] <= SEMESTER_MAX
        and type(m.get("sks")) is int and SKS_MIN <= m["sks"] <= SKS_MAX
        and m.get("nilai") in BOBOT
        and isinstance(m.get("nama"), str) and rapikan_nama(m["nama"]) != ""
    )


def muat_data():
    """Baca nilai.json (design 4.2). Kalau belum ada, mulai dari data kosong.
    Kalau seluruh file tidak bisa dibaca, mulai dari data kosong dan tandai
    supaya seluruh file dicadangkan sebelum penyimpanan pertama.
    Kalau hanya sebagian data yang rusak, data itu dilewati (dicatat di
    keadaan["data_rusak"]) dan data lain tetap dimuat. File lama tidak diubah di sini."""
    if not FILE_DATA.exists():
        return []
    try:
        with open(FILE_DATA, encoding="utf-8") as f:
            isi = json.load(f)
    # ValueError mencakup JSONDecodeError (bukan JSON) dan UnicodeDecodeError (bukan UTF-8)
    except (ValueError, OSError):
        isi = None
    # Bukan list: tidak ada data yang bisa dipisahkan, seluruh file dianggap rusak
    if not isinstance(isi, list):
        keadaan["file_rusak"] = True
        print("Peringatan: data tersimpan tidak bisa dibaca. Aplikasi dimulai dengan data kosong.")
        return []

    data = []
    id_terlihat = set()
    for m in isi:
        # id kembar: data pertama dipakai, data kedua dianggap rusak
        if matkul_valid(m) and m["id"] not in id_terlihat:
            id_terlihat.add(m["id"])
            # Simpan hanya 5 kunci yang dipakai, dengan nama yang sudah dirapikan
            data.append({"id": m["id"], "semester": m["semester"], "nama": rapikan_nama(m["nama"]),
                         "sks": m["sks"], "nilai": m["nilai"]})
        else:
            keadaan["data_rusak"].append(m)

    if keadaan["data_rusak"]:
        print(f"Peringatan: {len(keadaan['data_rusak'])} data tersimpan tidak bisa dibaca dan dilewati.")
    return data


def nama_cadangan():
    """nilai_rusak.json, atau nilai_rusak_<waktu>.json kalau sudah ada."""
    kandidat = FOLDER / "nilai_rusak.json"
    if not kandidat.exists():
        return kandidat
    waktu = datetime.now().strftime("%Y%m%d-%H%M%S")
    kandidat = FOLDER / f"nilai_rusak_{waktu}.json"
    ke = 2
    while kandidat.exists():  # kalau di detik yang sama sudah ada juga
        kandidat = FOLDER / f"nilai_rusak_{waktu}_{ke}.json"
        ke += 1
    return kandidat


def simpan_data(data):
    """Tulis data ke nilai.json (design 4.1). Mengembalikan True kalau berhasil.
    Data ditulis dulu ke file sementara, lalu os.replace() menggantikan nilai.json,
    supaya nilai.json lama tidak rusak kalau penulisan terhenti di tengah jalan."""
       # Cadangkan dulu yang rusak, supaya isinya tidak hilang (design 4.2)
    if keadaan["file_rusak"] and FILE_DATA.exists():
        # Seluruh file tidak terbaca: salin utuh
        cadangan = nama_cadangan()
        try:
            shutil.copyfile(FILE_DATA, cadangan)
        except OSError:
            print("Gagal menyimpan data. Perubahan tidak disimpan, silakan coba lagi.")
            return False
        print("Data yang rusak sudah dicadangkan.")
    elif keadaan["data_rusak"]:
        # Hanya sebagian data yang rusak: tulis data itu saja
        cadangan = nama_cadangan()
        try:
            with open(cadangan, "w", encoding="utf-8") as f:
                json.dump(keadaan["data_rusak"], f, indent=2, ensure_ascii=False)
        except OSError:
            print("Gagal menyimpan data. Perubahan tidak disimpan, silakan coba lagi.")
            return False
        print("Data yang rusak sudah dicadangkan.")
    keadaan["file_rusak"] = False
    keadaan["data_rusak"] = []
    sementara = FOLDER / "nilai.json.tmp"
    try:
        with open(sementara, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
        os.replace(sementara, FILE_DATA)
    except OSError:
        try:
            sementara.unlink()
        except OSError:
            pass
        print("Gagal menyimpan data. Perubahan tidak disimpan, silakan coba lagi.")
        return False
    return True


def terapkan(data, data_baru):
    """Simpan data_baru. Kalau berhasil, data di memori ikut diganti.
    Kalau gagal, data di memori tetap versi terakhir yang tersimpan."""
    if simpan_data(data_baru):
        data[:] = data_baru  # ganti isi list yang sama, bukan membuat list baru
        return True
    return False


# ==================================================
# PENANGANAN ERROR TAK TERDUGA
# ==================================================

def catat_error():
    """Tulis detail error (traceback) ke error.log dan kembalikan kode errornya.
    Kode = waktu kejadian; kalau ada beberapa error di detik yang sama, diberi -2, -3, ..."""
    kode = datetime.now().strftime("E%Y%m%d-%H%M%S")
    jumlah_kode[kode] = jumlah_kode.get(kode, 0) + 1
    if jumlah_kode[kode] > 1:
        kode = f"{kode}-{jumlah_kode[kode]}"
    try:
        with open(FILE_LOG, "a", encoding="utf-8") as f:
            f.write(f"--- {kode} ---\n")
            f.write(traceback.format_exc() + "\n")
    except OSError:
        pass  # kalau log pun gagal ditulis, app tetap jalan
    return kode


def lapor_error():
    """Tampilkan pesan untuk user, lengkap dengan kode error yang sama dengan di error.log."""
    kode = catat_error()
    print("Maaf, terjadi kesalahan. Data yang sudah tersimpan tetap aman.")
    print(f"Silakan coba lagi. Kalau terus terjadi, kirim kode {kode} ke {KONTAK_PENGEMBANG}.")


# ==================================================
# PROGRAM UTAMA
# ==================================================

# Nomor menu -> fungsi yang dijalankan.
# Ditaruh di sini (setelah semua fungsi menu dibuat), karena Python membaca file
# dari atas ke bawah: nama fungsi baru dikenal setelah baris "def"-nya dibaca.
MENU = {
    "1": menu_tambah,
    "2": menu_lihat,
    "3": menu_ubah,
    "4": menu_hapus,
    "5": menu_ips,
    "6": menu_ipk,
    "7": menu_target,
}


def jalankan(data):
    """Loop menu utama. Pilihan 0 keluar, 1-7 menjalankan fungsi di MENU."""
    while True:
        print(TEKS_MENU)
        pilihan = input("Pilih menu: ").strip()
        if pilihan == "0":
            # Tidak perlu simpan lagi: setiap perubahan sudah langsung disimpan.
            print("Keluar. Data sudah tersimpan.")
            return
        if pilihan not in MENU:
            print("Pilihan tidak ada. Ketik angka 0-7.")
            continue
        try:
            MENU[pilihan](data)
        except Batal:
            print("Dibatalkan, kembali ke menu.")
        except EOFError:
            raise  # Ctrl+D: keluar, bukan error tak terduga
        except Exception:
            lapor_error()  # jaring pengaman (design 4.3)


def main():
    try:
        # Jaring pengaman juga melindungi saat memuat data (design 4.3)
        try:
            data = muat_data()
        except Exception:
            lapor_error()
            data = []
            keadaan["file_rusak"] = True  # jangan timpa file sebelum dicadangkan
        jalankan(data)
    except (KeyboardInterrupt, EOFError):  # Ctrl+C / Ctrl+D
        print("\nKeluar. Data sudah tersimpan.")


if __name__ == "__main__":
    main()