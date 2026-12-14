# Use Case: IPKalc

## 1. Aktor

| Aktor | Deskripsi |
|---|---|
| Mahasiswa | Pengguna aplikasi yang mencatat data mata kuliah, menghitung IPS dan IPK, serta melakukan simulasi target IPK melalui menu bernomor di terminal. |

IPKalc hanya memiliki satu aktor. Semua use case dijalankan langsung oleh mahasiswa melalui nomor menunya, dan tidak ada aktor lain.

## 2. Daftar Use Case

Nomor use case tidak harus sama dengan nomor menu. Urutan menu mengikuti pola CRUD (tambah, lihat, ubah, hapus), lalu fitur perhitungan.

| ID | Use Case | Menu | Requirement | Sprint |
|---|---|---:|---|---:|
| UC-01 | Menambah Mata Kuliah | 1 | R1, R7 | 1 |
| UC-02 | Melihat Daftar Mata Kuliah | 2 | R2 | 1 |
| UC-03 | Menghapus Mata Kuliah | 4 | R3, R7 | 1 |
| UC-04 | Menghitung IPS | 5 | R4, NF4 | 2 |
| UC-05 | Menghitung IPK | 6 | R5, NF4 | 2 |
| UC-06 | Mensimulasikan Target IPK | 7 | R6, NF4 | 2 |
| UC-07 | Mengubah Mata Kuliah | 3 | R8, R7 | 2 |

Penyimpanan dan pemuatan data (R7) tidak dibuat sebagai use case tersendiri karena tidak dipilih mahasiswa melalui menu. Data dimuat secara otomatis saat aplikasi dibuka dan disimpan secara otomatis setelah mahasiswa berhasil menambah, mengubah, atau menghapus mata kuliah.

R7 dikembangkan pada Sprint 1 sebagai mekanisme penyimpanan dan pemuatan data, kemudian digunakan kembali oleh UC-07 pada Sprint 2.

Diagram use case tersedia pada `use_case_diagram.png`.

## 3. Ketentuan Umum

Pesan yang ditulis di antara tanda kutip merupakan pesan yang direncanakan untuk ditampilkan aplikasi dan akan digunakan sebagai *expected result* pada `05_testing.md`.

### 3.1 Batasan Data

- **Semester:** bilangan bulat 1–14.
- **SKS:** bilangan bulat 1–6.
- **Nilai huruf:** A, AB, B, BC, C, D, E (skala ITS). Huruf kecil diterima dan disimpan sebagai huruf besar.
- **Nama mata kuliah:** tidak boleh sama dengan mata kuliah lain di semester yang sama. Perbandingan tidak membedakan huruf besar/kecil dan mengabaikan spasi berlebih. Contohnya, "kalkulus 1" dianggap sama dengan "Kalkulus 1". Nama yang sama di semester berbeda tetap diterima.

### 3.2 Arti Enter Kosong

| Pertanyaan | Enter kosong berarti |
|---|---|
| Pilih menu | Bukan pilihan: "Pilihan tidak ada. Ketik angka 0-7." |
| Semua isian di UC-01 dan UC-04; target IPK dan SKS per semester di UC-06 | Batal: "Dibatalkan, kembali ke menu." |
| Semester di UC-02 | Tampilkan semua semester |
| Jumlah semester di UC-06 | 1 semester |
| Nomor mata kuliah di UC-03 dan UC-07 | Batal: "Dibatalkan, kembali ke menu." |
| Semester, nama, SKS, dan nilai baru di UC-07 | Isi lama dipakai (tidak diubah) |
| Konfirmasi y/n di UC-03 dan UC-07 | Batal, data tetap |

### 3.3 Data Kosong

Jika belum ada mata kuliah sama sekali, UC-02 sampai UC-07 menampilkan:

"Belum ada mata kuliah. Tambahkan dulu lewat menu 1."

Setelah menampilkan pesan tersebut, aplikasi kembali ke menu utama.

### 3.4 Penyimpanan dan Pemuatan Data (R7)

- Saat aplikasi dibuka, data dimuat dari `nilai.json`. Jika file belum ada, aplikasi dimulai dengan data kosong.
- Jika `nilai.json` tidak bisa dibaca sama sekali (bukan format JSON, bukan teks UTF-8, atau isinya bukan daftar mata kuliah), aplikasi menampilkan "Peringatan: data tersimpan tidak bisa dibaca. Aplikasi dimulai dengan data kosong."
- Jika `nilai.json` bisa dibaca tetapi sebagian datanya tidak valid (misalnya SKS di luar rentang 1–6, atau id kembar), hanya data itu yang dilewati dan data lainnya tetap dimuat. Aplikasi menampilkan "Peringatan: N data tersimpan tidak bisa dibaca dan dilewati." dengan N sebagai jumlah data yang dilewati. Untuk id kembar, data pertama dipakai dan data kedua dianggap rusak.
- Data disimpan setiap kali mahasiswa berhasil menambah, mengubah, atau menghapus mata kuliah, sehingga perubahan tidak hilang walaupun aplikasi ditutup paksa.
- Sebelum penyimpanan pertama, bagian yang rusak dicadangkan ke `nilai_rusak.json` dan aplikasi menampilkan "Data yang rusak sudah dicadangkan." Jika `nilai.json` tidak bisa dibaca sama sekali, seluruh isi file disalin. Jika hanya sebagian data yang rusak, hanya data yang dilewati yang ditulis ke cadangan.
- Jika penyimpanan gagal, aplikasi menampilkan "Gagal menyimpan data. Perubahan tidak disimpan, silakan coba lagi." dan data sebelumnya tetap dipertahankan.



### 3.5 Keluar dan Error Tak Terduga (NF1, NF2)

- Aplikasi hanya berhenti lewat menu `0`, Ctrl+C, atau Ctrl+D. Ctrl+C dan Ctrl+D menampilkan "Keluar. Data sudah tersimpan." tanpa menampilkan error.
- Data yang berhasil ditambahkan, diubah, atau dihapus sudah disimpan ke `nilai.json` sebelum aplikasi berhenti. Oleh karena itu, data tetap tersedia ketika aplikasi dijalankan kembali setelah Ctrl+C atau Ctrl+D.
- Error yang tidak terduga tidak membuat aplikasi berhenti. Aplikasi menampilkan pesan berikut, mencatat detailnya ke `error.log` dengan kode yang sama, lalu kembali ke menu:

> Maaf, terjadi kesalahan. Data yang sudah tersimpan tetap aman.  
> Silakan coba lagi. Kalau terus terjadi, kirim kode E20261204-095024 ke `<KONTAK_PENGEMBANG>`.

Format kode error dijelaskan pada `04_design.md`.

## 4. Deskripsi Use Case

Contoh pesan pada bagian ini menggunakan data awal berikut:

| No | Smt | Mata Kuliah | SKS | Nilai |
|---:|---:|---|---:|---|
| 1 | 1 | Kalkulus 1 | 3 | A |
| 2 | 1 | Dasar Pemrograman | 4 | AB |
| 3 | 1 | Fisika 1 | 3 | B |
| 4 | 2 | Struktur Data | 4 | A |
| 5 | 2 | Aljabar Linear | 3 | BC |

### UC-01: Menambah Mata Kuliah (R1, R7)

| Bagian | Keterangan |
|---|---|
| Aktor | Mahasiswa |
| Requirement | R1, R7 |
| Menu | 1 |
| Precondition | Menu utama ditampilkan. |
| Postcondition | Mata kuliah baru tercatat dan tersimpan di `nilai.json`. |

**Langkah**

1. Mahasiswa memilih menu `1`.
2. Aplikasi menanyakan semester, nama mata kuliah, SKS, dan nilai satu per satu.
3. Aplikasi menyimpan data ke `nilai.json`.
4. Aplikasi menampilkan "Matkul 6 ditambahkan: Kimia Dasar (semester 3, 2 SKS, B)".

**Input salah** (aplikasi menampilkan pesan lalu menanyakan isian yang sama lagi):

- Semester bukan angka → "Harus berupa angka bulat".
- Semester di luar 1–14 → "Harus antara 1 dan 14".
- Nama sudah ada di semester yang sama (huruf besar/kecil dan spasi berlebih diabaikan) → "Kalkulus 1 sudah ada di semester 1".
- Nama yang sama di semester lain → diterima.
- SKS bukan angka → "Harus berupa angka bulat".
- SKS di luar 1–6 → "Harus antara 1 dan 6".
- Nilai tidak valid → "Nilai harus salah satu dari: A, AB, B, BC, C, D, E".
- Nilai huruf kecil (`ab`) → diterima sebagai `AB`.
- Enter kosong di isian mana pun → "Dibatalkan, kembali ke menu." dan data tidak bertambah.

### UC-02: Melihat Daftar Mata Kuliah (R2)

| Bagian | Keterangan |
|---|---|
| Aktor | Mahasiswa |
| Requirement | R2 |
| Menu | 2 |
| Precondition | Menu utama ditampilkan. |
| Postcondition | Tabel mata kuliah ditampilkan. Data tidak berubah. |

**Langkah**

1. Mahasiswa memilih menu `2`.
2. Aplikasi menanyakan semester. Enter kosong berarti semua semester.
3. Aplikasi menampilkan tabel (No, Smt, Mata Kuliah, SKS, Nilai) dan baris "Total: 5 matkul, 17 SKS".

Jika hanya satu semester yang ditampilkan, kolom No tetap memakai nomor dari tabel lengkap, supaya sama dengan nomor di menu ubah dan hapus. Contohnya, semester 2 menampilkan Struktur Data dengan No 4 dan Aljabar Linear dengan No 5, lalu "Total: 2 matkul, 7 SKS".


**Input salah**

- Belum ada data → "Belum ada mata kuliah. Tambahkan dulu lewat menu 1."
- Semester tanpa data → "Tidak ada mata kuliah di semester 5".
- Semester bukan angka atau di luar 1–14 → pesan yang sama seperti UC-01, lalu ditanya lagi.

### UC-03: Menghapus Mata Kuliah (R3, R7)

| Bagian | Keterangan |
|---|---|
| Aktor | Mahasiswa |
| Requirement | R3, R7 |
| Menu | 4 |
| Precondition | Menu utama ditampilkan. |
| Postcondition | Jika penghapusan dikonfirmasi, mata kuliah terhapus dan perubahan tersimpan di `nilai.json`. Jika dibatalkan, data tetap seperti semula. |

**Langkah**

1. Mahasiswa memilih menu `4`.
2. Aplikasi menampilkan tabel supaya mahasiswa tahu nomornya, lalu menanyakan nomor.
3. Aplikasi meminta konfirmasi "Yakin hapus 'Aljabar Linear'? (y/n)".
4. Kalau `y`, aplikasi menghapus, menyimpan, dan menampilkan "Matkul 5 dihapus: Aljabar Linear".

**Input salah**

- Nomor tidak ada → "Matkul nomor 99 tidak ditemukan", lalu ditanya lagi.
- Nomor bukan angka → "Harus berupa angka bulat", lalu ditanya lagi.
- Konfirmasi selain y/n → "Ketik y atau n", lalu ditanya lagi.
- Konfirmasi `n` atau Enter kosong → "Batal menghapus." dan data tetap.
- Enter kosong saat ditanya nomor → "Dibatalkan, kembali ke menu."
- Belum ada data → "Belum ada mata kuliah. Tambahkan dulu lewat menu 1."

### UC-04: Menghitung IPS (R4, NF4)

| Bagian | Keterangan |
|---|---|
| Aktor | Mahasiswa |
| Requirement | R4, NF4 |
| Menu | 5 |
| Precondition | Menu utama ditampilkan. |
| Postcondition | IPS satu semester ditampilkan dengan 2 angka di belakang koma. Data tidak berubah. |

**Langkah**

1. Mahasiswa memilih menu `5`.
2. Aplikasi menanyakan semester.
3. Aplikasi menampilkan "IPS semester 1: 3.50 (10 SKS)".

**Input salah**

- Semester tanpa data → "Tidak ada data di semester 5".
- Semester bukan angka atau di luar 1–14 → pesan yang sama seperti UC-01, lalu ditanya lagi.
- Enter kosong → "Dibatalkan, kembali ke menu."
- Belum ada data → "Belum ada mata kuliah. Tambahkan dulu lewat menu 1."

### UC-05: Menghitung IPK (R5, NF4)

| Bagian | Keterangan |
|---|---|
| Aktor | Mahasiswa |
| Requirement | R5, NF4 |
| Menu | 6 |
| Precondition | Menu utama ditampilkan. |
| Postcondition | IPK ditampilkan dengan 2 angka di belakang koma. Data tidak berubah. |

**Langkah**

1. Mahasiswa memilih menu `6`.
2. Aplikasi menampilkan "IPK: 3.44 (17 SKS dari 2 semester)".

**Input salah**

- Belum ada data → "Belum ada mata kuliah. Tambahkan dulu lewat menu 1." (tanpa error pembagian dengan nol).

### UC-06: Mensimulasikan Target IPK (R6, NF4)

| Bagian | Keterangan |
|---|---|
| Aktor | Mahasiswa |
| Requirement | R6, NF4 |
| Menu | 7 |
| Precondition | Menu utama ditampilkan. |
| Postcondition | Hasil simulasi ditampilkan. Data tidak berubah. |

**Langkah**

1. Mahasiswa memilih menu `7`.
2. Aplikasi menampilkan IPK sekarang.
3. Aplikasi menanyakan pilihan menu menghitung target IPK, 'Target semester depan' atau 'Target sampai lulus'
4. Untuk menu 'Target semester depan', pengguna memasukkan target ipk pada semester depan serta SKS yang akan diambil di semester depan. Sedangkan untuk menu 'Target sampai lulus', pengguna memasukkan target ipk hingga lulus serta total SKS yang ditempuh (atau akan ditempuh) selama masa perkuliahan.
4. Aplikasi menampilkan IPS minimal yang dibulatkan ke atas ke 2 desimal. Aplikasi juga menampilkan kombinasi huruf minimal yang harus didapat untuk mencapai IPK. Contohnya:
- Menu 'Target semester depan':

Target IPK (0-4): 3.58
SKS semester depan (1-24): 24
Butuh IPS minimal 3.86 (semester depan, 24 SKS), minimal harus A
Contoh kombinasi nilai yang cukup:
  - 18 SKS A + 6 SKS AB
  - 21 SKS A + 3 SKS B
  - 22 SKS A + 2 SKS BC


- Menu 'Target sampai lulus':

Target IPK (0-4): 3.8
Total SKS untuk lulus (1-200) [144]: 150
Butuh rata-rata IPS minimal 3.88 dari sisa 136 SKS sampai lulus.
Contoh kombinasi nilai yang cukup:
  - 101 SKS A + 35 SKS AB
  - 119 SKS A + 17 SKS B
  - 125 SKS A + 11 SKS BC

**Input salah**

- Target di luar 0–4 → "Harus antara 0 dan 4".
- Target bukan angka → "Harus berupa angka, contoh: 3.50".
- SKS bukan angka bulat → "Harus berupa angka bulat".
- SKS di luar 1–24 → "Harus antara 1 dan 24".
- Jumlah semester bukan angka bulat → "Harus berupa angka bulat".
- Target dengan koma (`3,6`) → diterima sebagai 3.6.
- Hasil di atas 4 (misalnya target 3.9, 20 SKS, 1 semester) → "Target tidak bisa dicapai: butuh IPS 4.29, padahal maksimal 4.00."
- Hasil 0 atau kurang → "Target sudah pasti tercapai, berapa pun nilai yang didapat nanti."
- Enter kosong pada target atau SKS → "Dibatalkan, kembali ke menu."
- Belum ada data → "Belum ada mata kuliah. Tambahkan dulu lewat menu 1."
- Enter kosong pada total SKS kelulusan → menggunakan nilai bawaan 144 SKS.

### UC-07: Mengubah Mata Kuliah (R8, R7)

| Bagian | Keterangan |
|---|---|
| Aktor | Mahasiswa |
| Requirement | R8, R7 |
| Menu | 3 |
| Precondition | Menu utama ditampilkan. |
| Postcondition | Jika perubahan dikonfirmasi, data mata kuliah diperbarui dan tersimpan di `nilai.json`. Jika perubahan dibatalkan atau tidak ada perubahan, data tetap seperti semula. |

**Langkah**

1. Mahasiswa memilih menu `3`.
2. Aplikasi menampilkan tabel, lalu menanyakan nomor mata kuliah.
3. Aplikasi menanyakan semester, nama, SKS, dan nilai baru. Isi lama ditampilkan di dalam tanda kurung siku, misalnya `SKS (1-6) [3]:`, dan Enter kosong berarti tidak diubah. ID mata kuliah tidak ikut berubah.
4. Aplikasi menampilkan ringkasan, misalnya "Perubahan: Nilai BC -> B", lalu meminta konfirmasi "Simpan perubahan? (y/n)".
5. Kalau `y`, aplikasi menyimpan dan menampilkan "Matkul 5 diubah: Aljabar Linear (semester 2, 3 SKS, B)".

Pengecekan nama duplikat hanya membandingkan mata kuliah yang sedang diubah dengan mata kuliah lain, bukan dengan datanya sendiri.

**Input salah**

- Nomor tidak ada → "Matkul nomor 99 tidak ditemukan", lalu ditanya lagi.
- Nomor bukan angka → "Harus berupa angka bulat", lalu ditanya lagi.
- Semester, SKS, atau nilai tidak valid → pesan yang sama seperti UC-01, lalu ditanya lagi.
- Tidak ada isian yang diganti → "Tidak ada perubahan." dan langsung kembali ke menu.
- Semester dan nama baru berbenturan dengan mata kuliah lain → "Gagal: Kalkulus 1 sudah ada di semester 1. Tidak ada yang diubah."
- Konfirmasi selain y/n → "Ketik y atau n", lalu ditanya lagi.
- Konfirmasi `n` atau Enter kosong → "Batal mengubah." dan data tetap.
- Enter kosong saat ditanya nomor → "Dibatalkan, kembali ke menu."
- Belum ada data → "Belum ada mata kuliah. Tambahkan dulu lewat menu 1."