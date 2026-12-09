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


# ==================================================
# FUNGSI INPUT
# ==================================================

def tanya(pertanyaan):
    pass


def tanya_int(pertanyaan, minimal, maksimal):
    pass


def tanya_float(pertanyaan):
    pass


def tanya_nilai(pertanyaan):
    pass


def tanya_ya_tidak(pertanyaan):
    pass


def tanya_atau_tetap(fungsi_tanya, *argumen):
    pass


# ==================================================
# FUNGSI BANTU
# ==================================================

def rapikan_nama(teks):
    pass


def cari_duplikat(data, semester, nama, kecuali=None):
    pass


def pilih_matkul(data):
    pass


# ==================================================
# FUNGSI FITUR
# ==================================================

def menu_tambah(data):
    pass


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
