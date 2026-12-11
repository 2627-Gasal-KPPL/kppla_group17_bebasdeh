import json
import os
import shutil
import traceback
from datetime import datetime
from pathlib import Path


# ==================================================
# KONSTANTA
# ==================================================

BOBOT = {
    "A": 4,
    "AB": 3.5,
    "B": 3,
    "BC": 2.5,
    "C": 2,
    "D": 1,
    "E": 0
}

SEMESTER_MIN = 1
SEMESTER_MAX = 14

SKS_MIN = 1
SKS_MAX = 6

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
# file_rusak = True artinya nilai.json lama rusak, jadi harus dicadangkan dulu sebelum ditimpa.
keadaan = {"file_rusak": False}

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


def tanya_float(pertanyaan):
    pass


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
    pass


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
    pass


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


def hitung_ip(data):
    pass


def menu_ips(data):
    pass


def menu_ipk(data):
    pass


def menu_target(data):
    pass


def huruf_minimal(ips_min):
    pass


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
    Kalau rusak, mulai dari data kosong dan tandai supaya file lama dicadangkan
    sebelum penyimpanan pertama. File lama tidak diubah di sini."""
    if not FILE_DATA.exists():
        return []
    try:
        with open(FILE_DATA, encoding="utf-8") as f:
            isi = json.load(f)
    # ValueError mencakup JSONDecodeError (bukan JSON) dan UnicodeDecodeError (bukan UTF-8)
    except (ValueError, OSError):
        isi = None
    # File dianggap rusak kalau: bukan list, ada data tidak valid, atau ada id kembar
    if (not isinstance(isi, list)
            or not all(matkul_valid(m) for m in isi)
            or len({m["id"] for m in isi}) < len(isi)):
        keadaan["file_rusak"] = True
        print("Peringatan: data tersimpan tidak bisa dibaca. Aplikasi dimulai dengan data kosong.")
        return []
    # Simpan hanya 5 kunci yang dipakai, dengan nama yang sudah dirapikan
    return [{"id": m["id"], "semester": m["semester"], "nama": rapikan_nama(m["nama"]),
             "sks": m["sks"], "nilai": m["nilai"]} for m in isi]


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
    # Cadangkan dulu file lama yang rusak, supaya isinya tidak hilang (design 4.2)
    if keadaan["file_rusak"] and FILE_DATA.exists():
        cadangan = nama_cadangan()
        try:
            shutil.copyfile(FILE_DATA, cadangan)
        except OSError:
            print("Gagal menyimpan data. Perubahan tidak disimpan, silakan coba lagi.")
            return False
        print("Data lama yang rusak sudah dicadangkan.")
    keadaan["file_rusak"] = False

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