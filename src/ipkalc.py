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

FILE_DATA = Path(__file__).parent / "nilai.json"
FILE_LOG = Path(__file__).parent / "error.log"

KONTAK_PENGEMBANG = "email-kampus-asli"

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

def rapikan_nama(teks):
    """Buang spasi berlebih: '  Kalkulus   1 ' -> 'Kalkulus 1'."""
    return " ".join(teks.split())

def cari_duplikat(data, semester, nama, kecuali=None):
    """Cari matkul lain dengan nama sama di semester yang sama.  Huruf besar/kecil dan spasi berlebih diabaikan.
    kecuali = id matkul yang sedang diubah (dipakai menu ubah)."""
    kunci = rapikan_nama(nama).casefold()
    for m in data:
        if (m["id"] != kecuali and m["semester"] == semester
                and rapikan_nama(m["nama"]).casefold() == kunci):
            return m
    return None


def pilih_matkul(data):
    pass


# ==================================================
# FUNGSI FITUR
# ==================================================

def menu_tambah(data):
    """Menu 1 / UC-01: tambah mata kuliah (R1, R7)."""
    print("\n-- Tambah Mata Kuliah --  (Enter kosong = batal)")
    semester = tanya_int(f"Semester ({SEMESTER_MIN}-{SEMESTER_MAX}): ", SEMESTER_MIN, SEMESTER_MAX)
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
    pass


def cetak_tabel(data):
    pass


def menu_ubah(data):
    pass


def menu_hapus(data):
    pass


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

def matkul_valid(data):
    pass


def muat_data():
    pass


def simpan_data(data):
    pass


# ==================================================
# PROGRAM UTAMA
# ==================================================

def main():
    data = muat_data()

    while True:
        print(TEKS_MENU)
        pilihan = input("Pilih menu: ")

        if pilihan == "0":
            print("Keluar.")
            break


if __name__ == "__main__":
    main()
