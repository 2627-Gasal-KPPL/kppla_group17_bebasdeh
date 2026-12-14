# kppla_group17_bebasdeh

# IPKalc

IPKalc merupakan aplikasi berbasis Command-Line Interface (CLI) menggunakan Python untuk membantu mahasiswa mengelola data mata kuliah, menghitung IPS dan IPK, serta melakukan simulasi target IPK.

## Fitur

1. Menambahkan mata kuliah.
2. Melihat daftar mata kuliah.
3. Mengubah data mata kuliah.
4. Menghapus mata kuliah.
5. Menghitung IPS per semester.
6. Menghitung IPK kumulatif.
7. Mensimulasikan target IPK untuk semester depan atau sampai lulus.

## Persyaratan

- Python versi 3.10 atau lebih baru.
- Tidak membutuhkan library tambahan di luar standard library Python.

## Cara Menjalankan

1. Download atau clone repository IPKalc.
2. Buka terminal pada folder utama repository.
3. Pastikan Python sudah terinstal dengan perintah:

   ```bash
   python3 --version
   ```

4. Jalankan aplikasi menggunakan perintah:

   ```bash
   python3 src/ipkalc.py
   ```

   Pada Windows, aplikasi dapat dijalankan menggunakan:

   ```bash
   py src/ipkalc.py
   ```

5. Pilih menu sesuai fitur yang ingin digunakan.

## Penyimpanan Data

Data mata kuliah disimpan secara otomatis pada file:

`src/nilai.json`

Aplikasi memuat data tersebut secara otomatis ketika dijalankan kembali.

Jika ditemukan data rusak, aplikasi akan memberikan peringatan dan melakukan pencadangan sesuai mekanisme yang telah ditentukan.

Detail error tak terduga dicatat pada file `src/error.log`.

## Pengembang

Kelompok 17