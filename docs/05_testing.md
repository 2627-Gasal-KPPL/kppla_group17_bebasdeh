# Testing: IPKalc

## Cara Testing

- Aplikasi dijalankan dengan `python3 src/ipkalc.py` dari folder repo.
- Sebelum setiap kelompok test, isi `src/nilai.json` dikembalikan ke data awal di bawah.
- Expected result diambil dari pesan di `docs/03_use_case/use_cases.md`.
- Actual result ditulis apa adanya sesuai yang muncul di layar, termasuk kalau gagal.
- Penulisan input: `1 → 3 → Kimia Dasar` artinya ketik `1`, Enter, ketik `3`, Enter, ketik `Kimia Dasar`, Enter. `(Enter)` artinya Enter tanpa mengetik apa pun.

## Data Awal

| No | Smt | Mata Kuliah       | SKS | Nilai |
| -- | --- | ----------------- | --- | ----- |
| 1  | 1   | Kalkulus 1        | 3   | A     |
| 2  | 1   | Dasar Pemrograman | 4   | AB    |
| 3  | 1   | Fisika 1          | 3   | B     |
| 4  | 2   | Struktur Data     | 4   | A     |
| 5  | 2   | Aljabar Linear    | 3   | BC    |

Isi `src/nilai.json` untuk data awal:

```json
[
  {"id": 1, "semester": 1, "nama": "Kalkulus 1", "sks": 3, "nilai": "A"},
  {"id": 2, "semester": 1, "nama": "Dasar Pemrograman", "sks": 4, "nilai": "AB"},
  {"id": 3, "semester": 1, "nama": "Fisika 1", "sks": 3, "nilai": "B"},
  {"id": 4, "semester": 2, "nama": "Struktur Data", "sks": 4, "nilai": "A"},
  {"id": 5, "semester": 2, "nama": "Aljabar Linear", "sks": 3, "nilai": "BC"}
]
```

Untuk test "saat data kosong", hapus dulu `src/nilai.json`.

## Temuan Sebelum Testing (review kode sprint 1)1

Saat kode sprint 1 di branch `docs/gadhiza-04-design` dicoba dijalankan pada 11 Desember 2026, aplikasi belum bisa dipakai:

| No | Yang ditemukan | Penyebab | Perbaikan |
| -- | -------------- | -------- | --------- |
| 1 | Aplikasi crash saat dibuka jika `nilai.json` sudah ada: `NameError: name 'json' is not defined` | Import `json`, `os`, `shutil`, `traceback`, `datetime` belum ada | Menambahkan import |
| 2 | Menu 1–7 tidak merespons, langsung kembali ke menu | `main()` masih kerangka lama dan tidak memanggil `jalankan()`, `MENU` belum ada | Menambahkan `MENU`, mengganti `main()` |
| 3 | Tabel tidak tampil dan menu hapus error | `cetak_tabel()` dan `pilih_matkul()` terdefinisi dua kali, versi kedua menimpa yang benar | Menghapus definisi duplikat |
| 4 | Variabel dan fungsi dipakai tapi belum dibuat (`FOLDER`, `keadaan`, `jumlah_kode`, `cek_data_kosong`), nama fungsi konfirmasi salah, parameter `matkul_valid()` salah | Kode disalin tanpa bagian pendukungnya | Menambahkan yang hilang, menyamakan nama |

Semua perbaikan ada di branch `fix/sprint1-code` (commit `5a9db98`). Test case di bawah dijalankan setelah perbaikan ini.

## Sprint 1 — Test Cases (Run 1)

Penguji: Deborah 
| ID | Req | UC | Input | Expected | Actual | Result |
| -- | --- | -- | ----- | -------- | ------ | ------ |
| T1 | R1 | UC-01 | `1 → 3 → Kimia Dasar → 2 → B` | Matkul 6 ditambahkan: Kimia Dasar (semester 3, 2 SKS, B) |Matkul 6 ditambahkan: Kimia Dasar (semester 3, 2 SKS, B)| <img width="988" height="406" alt="image" src="https://github.com/user-attachments/assets/477ede60-bbf1-413a-a69e-b78d840916a8" /> |
| T2 | R1 | UC-01 | `1 → 0` | Harus antara 1 dan 14, ditanya lagi |Harus antara 1 dan 14, ditanya lagi| <img width="814" height="544" alt="image" src="https://github.com/user-attachments/assets/df33f571-d06c-4754-9b3b-d41e8cc6f1f7" /> |
| T3 | R1 | UC-01 | `1 → abc` | Harus berupa angka bulat, ditanya lagi |Harus berupa angka bulat, ditanya lagi| <img width="766" height="564" alt="image" src="https://github.com/user-attachments/assets/8bebc753-8523-4876-a107-447917f2a538" /> |
| T4 | R1 | UC-01 | `1 → 3 → Fisika → 9` | Harus antara 1 dan 6, ditanya lagi |Harus antara 1 dan 6| <img width="808" height="648" alt="image" src="https://github.com/user-attachments/assets/f602539e-1476-4949-9feb-5910a1eb9137" /> |
| T5 | R1 | UC-01 | `1 → 3 → Basis Data → 2 → F` | Nilai harus salah satu dari: A, AB, B, BC, C, D, E | Nilai harus salah satu dari: A, AB, B, BC, C, D, E| <img width="920" height="668" alt="image" src="https://github.com/user-attachments/assets/80b21673-12eb-4f06-99d1-3670c12ee374" /> |
| T6 | R1 | UC-01 | `1 → 3 → Basis Data → 2 → ab` | Diterima, tersimpan sebagai AB |Matkul 7 ditambahkan: Basis Data (semester 3, 2 SKS, AB)| <img width="928" height="498" alt="image" src="https://github.com/user-attachments/assets/cc42df53-b436-4fee-88b0-1e039febef05" /> |
| T7 | R1 | UC-01 | `1 → 1 → (Enter)` | Dibatalkan, kembali ke menu. Data tidak bertambah |Dibatalkan, kembali ke menu.| <img width="798" height="662" alt="image" src="https://github.com/user-attachments/assets/13f3f709-0ff4-4522-af85-2a5d788861e3" /> |
| T8 | R1 | UC-01 | `1 → 1 →` nama ` kalkulus   1` (spasi berlebih di awal, tengah, akhir) | Kalkulus 1 sudah ada di semester 1, nama ditanya lagi | Kalkulus 1 sudah ada di semester 1| <img width="770" height="466" alt="image" src="https://github.com/user-attachments/assets/c4fc50dc-afc2-437d-9485-c1fbda7c33d8" /> |
| T9 | R1 | UC-01 | `1 → 2 → Kalkulus 1 → 3 → A` | Diterima, karena semesternya berbeda |Matkul 6 ditambahkan: Kalkulus 1 (semester 2, 3 SKS, A)| <img width="880" height="548" alt="image" src="https://github.com/user-attachments/assets/6d821fa0-a557-420a-8e3e-1bea42632822" /> |
| T10 | R2 | UC-02 | `2 → (Enter)` | Tabel 8 matkul, Total: 8 matkul, 24 SKS |Total: 8 matkul, 24 SKS| <img width="804" height="728" alt="image" src="https://github.com/user-attachments/assets/ef9bcc95-8a1b-408f-9efc-69da1e7c1d84" /> |
| T11 | R2 | UC-02 | `2 → 2` | Tabel berisi No 4 (Struktur Data), No 5 (Aljabar Linear), dan No 6 Kalkulus 1, Total: 3 matkul, 10 SKS |Tabel berisi No 4 (Struktur Data), No 5 (Aljabar Linear), dan No 6 Kalkulus 1, Total: 3 matkul, 10 SKS | <img width="592" height="564" alt="image" src="https://github.com/user-attachments/assets/93fbc0e3-b849-4a21-92cf-668f2df8addd" /> |
| T12 | R2 | UC-02 | `2` saat data kosong | Belum ada mata kuliah. Tambahkan dulu lewat menu 1. | Belum ada mata kuliah. Tambahkan dulu lewat menu 1. | <img width="1084" height="188" alt="image" src="https://github.com/user-attachments/assets/08bb472f-896c-40ef-8cf0-7d129ec3769b" /> |
| T13 | R2 | UC-02 | `2 → 5` | Tidak ada mata kuliah di semester 5 |Tidak ada mata kuliah di semester 5| <img width="720" height="572" alt="image" src="https://github.com/user-attachments/assets/b11fdd24-bdb7-4093-bfd3-b50565d28dec" /> |
| T21 | R3 | UC-03 | `4 → 5 → y` | Matkul 5 dihapus: Aljabar Linear |Yakin hapus 'Aljabar Linear'? (y/n): y; Matkul 5 dihapus: Aljabar Linear| <img width="764" height="410" alt="image" src="https://github.com/user-attachments/assets/735017e9-3897-4b6c-b9b0-712e3033005b" /> |
| T22 | R3 | UC-03 | `4 → 99` | Matkul nomor 99 tidak ditemukan, ditanya lagi |Matkul nomor 99 tidak ditemukan dan ditanya lagi| <img width="750" height="650" alt="image" src="https://github.com/user-attachments/assets/a4eb4eb3-cb08-474c-9396-557adb6f16e1" /> |
| T23 | R3 | UC-03 | `4 → abc` | Harus berupa angka bulat, ditanya lagi |Matkul nomor abc tidak ditemukan, ditanya lagi| <img width="792" height="590" alt="image" src="https://github.com/user-attachments/assets/7a2856a1-a316-4db7-9698-397e7618653d" /> |
| T24 | R3 | UC-03 | `4 → 5 → n` | Batal menghapus. Data tetap 7 matkul |Batal menghapus. Data tetap 7 matkul.| <img width="776" height="532" alt="image" src="https://github.com/user-attachments/assets/c58f40a4-a6c7-4abd-8489-4e3a79d32539" /> |
| T25 | R3 | UC-03 | `4 → 5 → x` | Ketik y atau n, ditanya lagi | Ketik y atau n, lalu ditanya lagi| <img width="766" height="698" alt="image" src="https://github.com/user-attachments/assets/c21a41fc-20ba-4e0f-9013-89ca3590e5f7" /> |
| T37 | R7 | — | Tambah data, pilih `0`, buka app lagi, pilih `2` | Data yang ditambahkan masih ada |Data yang ditambahkan masih tersimpan dan bisa dibuka kembali.| <img width="1086" height="1160" alt="image" src="https://github.com/user-attachments/assets/2953adfa-1dd0-42bb-8af7-2f721e469bd8" /> <img width="1048" height="1152" alt="image" src="https://github.com/user-attachments/assets/ade9c3b3-76af-4b0b-b2d6-8f6fe68f21a8" /> |
| T38 | R7 | — | Hapus `src/nilai.json`, buka app, pilih `2` | Belum ada mata kuliah. Tambahkan dulu lewat menu 1. App tidak error |Belum ada mata kuliah. Tambahkan dulu lewat menu 1.| <img width="736" height="354" alt="image" src="https://github.com/user-attachments/assets/63b29823-c9d3-493e-8110-6e25089ea31d" /> <img width="678" height="866" alt="image" src="https://github.com/user-attachments/assets/b7b3af9f-62ed-4d9f-94c8-b880b989c9d8" /> |
| T39 | R7, NF1 | — | Isi `src/nilai.json` dengan `{rusak`, buka app | Peringatan: data tersimpan tidak bisa dibaca. Aplikasi dimulai dengan data kosong. Isi file tidak berubah |Peringatan: data tersimpan tidak bisa dibaca. Aplikasi dimulai dengan data kosong.| <img width="1298" height="1578" alt="image" src="https://github.com/user-attachments/assets/bfaf0e32-0d8c-4b1b-b6ac-fa312254669f" /> |
| T42 | NF1 | — | Pilih menu `8`, lalu `abc`, lalu Ctrl+C | Pilihan tidak ada. Ketik angka 0-7. (dua kali), lalu Keluar. Data sudah tersimpan. |Pilihan tidak ada. Ketik angka 0-7.| <img width="920" height="1130" alt="image" src="https://github.com/user-attachments/assets/687edc00-8035-4027-9bb2-1ece14614e8c" /> |Peringatan: data tersimpan tidak bisa dibaca. Aplikasi dimulai dengan data kosong.|Pass|
| T44 | NF1 | — | Sementara tambahkan `raise ValueError("uji")` di baris pertama isi `menu_lihat`, jalankan app, pilih `2`. Hapus baris itu setelah selesai | Maaf, terjadi kesalahan. Data yang sudah tersimpan tetap aman. Kode error muncul, kode yang sama tercatat di `error.log`, lalu kembali ke menu |Maaf, terjadi kesalahan. Data yang sudah tersimpan tetap aman.
Silakan coba lagi. Kalau terus terjadi, kirim kode E20261212-143750 ke 5025251072@student.its.ac.id. Data kode tersimpan di error.log| <img width="1240" height="552" alt="image" src="https://github.com/user-attachments/assets/9016ab6f-b4bc-4425-9410-f8b754a91706" /> |
| T45 | R3 | UC-03 | `4 → 2 → y`, lalu `2 → (Enter)` | Matkul 2 dihapus: Dasar Pemrograman. Tabel bernomor 1–4 tanpa lubang, Fisika 1 menjadi No 2 |Dasar Pemrograman terhapus, Fisika 1 menjadi No.2, angka terurut tanpa lubang.| <img width="1460" height="1204" alt="image" src="https://github.com/user-attachments/assets/fcc71745-e7cb-4a98-ad9f-60027305c922" /> |
| T46 | R1 | UC-01 | `1 → 1 → Kimia Dasar → 2 → B`, lalu `2 → (Enter)` | Matkul 4 ditambahkan: Kimia Dasar (semester 1, 2 SKS, B). Struktur Data bergeser menjadi No 5 |Matkul 4 ditambahkan: Kimia Dasar (semester 1, 2 SKS, B). Struktur Data bergeser menjadi No 5| <img width="1074" height="1090" alt="image" src="https://github.com/user-attachments/assets/401629a9-ef1d-4c70-befc-281437503bac" /> |
| T47 | R7 | — | Ubah SKS Kalkulus 1 di `src/nilai.json` menjadi `9`, buka app | Peringatan: data tersimpan tidak bisa dibaca. Aplikasi dimulai dengan data kosong. |Peringatan: data tersimpan tidak bisa dibaca. Aplikasi dimulai dengan data kosong.| <img width="1134" height="1304" alt="image" src="https://github.com/user-attachments/assets/2b1cd6fb-4dcb-415b-a420-79b153947641" /> |
| T48 | R7 | — | Lanjutan T47: `1 → 1 → Kimia Dasar → 2 → B` | Data lama yang rusak sudah dicadangkan. Lalu Matkul 1 ditambahkan. File `src/nilai_rusak.json` berisi isi file lama |Data lama yang rusak sudah dicadangkan.| <img width="1586" height="1432" alt="image" src="https://github.com/user-attachments/assets/f88b6af8-7d34-406d-83f7-5ce69308914e" /> |
| T49 | R7, NF1 | — | Jalankan `chmod a-w src` di terminal, buka app, `1 → 3 → Kimia Dasar → 2 → B`. Setelah selesai jalankan `chmod u+w src` | Gagal menyimpan data. |Gagal menyimpan data. Perubahan tidak disimpan, silakan coba lagi.| <img width="1164" height="228" alt="image" src="https://github.com/user-attachments/assets/7716c974-792d-4050-8176-e523f62fbf4e" /> |

Catatan Masukkan:
Seharusnya ketika user ingin memasukkan/mengedit matkul yang sebelumnya sudah ada, yang masuk ke nilai_rusak.json hanya matkul bersangkutan, bukan seluruh data yang ada (perbaikan di design dan use case, baru terpikirkan sekarang).

## Sprint 2 — Test Cases (Run 1)

**Penguji:** Deborah menguji fitur Gadhiza (ubah, IPS), Gadhiza menguji fitur Deborah (IPK, target).
Pada proses pengerjaan, terdapat perubahan lanjutan yang terlanjur digabungkan sebelum pengujian Sprint 2 Run 1 didokumentasikan. Karena itu, untuk memastikan hasil pengujian sesuai dengan implementasi pada tahap tersebut, pengujian dilakukan kembali menggunakan versi kode sebelum perubahan lanjutan dimasukkan.

Dengan begitu, hasil testing tetap mengacu pada versi implementasi yang sesuai dengan Sprint 2 Run 1, bukan pada kode yang sudah mengalami perubahan berikutnya.


| ID | Req | UC | Input | Expected | Actual | Result |
|:---|:---|:---|:---|:---|:---|:---|
| T14 | R8 | UC-07 | `3 → 5 → (Enter) → (Enter) → (Enter) → B → y` | Perubahan: Nilai BC → B, lalu Matkul 5 diubah: Aljabar Linear (semester 2, 3 SKS, B). |Perubahan: Nilai BC → B, lalu Matkul 5 diubah: Aljabar Linear (semester 2, 3 SKS, B).|Pass|
| T15 | R8 | UC-07 | `3 → 99` | Matkul nomor 99 tidak ditemukan, ditanya lagi. | Matkul nomor 99 tidak ditemukan, ditanya lagi.|Pass|
| T16 | R8 | UC-07 | `3 → 1 →` lalu `(Enter)` empat kali | Tidak ada perubahan. |Tidak ada perubahan. |Pass|
| T17 | R8 | UC-07 | `3 → 5 → 1 → Kalkulus 1 → (Enter) → (Enter)` | Gagal: Kalkulus 1 sudah ada di semester 1. Tidak ada yang diubah. |Gagal: Kalkulus 1 sudah ada di semester 1. Tidak ada yang diubah.|Pass|
| T18 | R8 | UC-07 | `3 → 5 → (Enter) → (Enter) → 9` | Harus antara 1 dan 6, ditanya lagi. |Harus antara 1 dan 6, ditanya lagi.|Pass|
| T19 | R8 | UC-07 | `3 → 5 → (Enter) → (Enter) → (Enter) → A → n` | Batal mengubah. Data tetap. |Batal mengubah. Data tetap.|Pass|
| T20 | R8 | UC-07 | `3` saat data kosong | Belum ada mata kuliah. Tambahkan dulu lewat menu 1. |Belum ada mata kuliah. Tambahkan dulu lewat menu 1.|Pass|
| T26 | R4, NF4 | UC-04 | `5 → 1` | IPS semester 1: 3.50 (10 SKS). |IPS semester 1: 3.50 (10 SKS).|Pass|
| T27 | R4, NF4 | UC-04 | `5 → 2` | IPS semester 2: 3.57 (7 SKS). |IPS semester 2: 3.57 (7 SKS).|Pass|
| T28 | R4 | UC-04 | `5 → 5` | Tidak ada data di semester 5. |Tidak ada data di semester 5.|Pass|
| T29 | R5 | UC-05 | `6` saat data kosong | Belum ada mata kuliah. Tambahkan dulu lewat menu 1. |Belum ada mata kuliah. Tambahkan dulu lewat menu 1. |Pass|
| T30 | R5, NF4 | UC-05 | `6` | IPK: 3.53 (17 SKS dari 2 semester). |IPK: 3.53 (17 SKS dari 2 semester).|Pass|
| T31 | R6, NF4 | UC-06 | `7 → 3.6 → 20→ 1 ` | Butuh IPS minimal 3.66 (semester depan, 20 SKS), minimal harus A. |Butuh IPS minimal 3.66 (semester depan, 20 SKS), minimal harus A.|Pass|
| T32 | R6 | UC-06 | `7  → 3.9 → 20 → 1` | Target tidak bisa dicapai: butuh IPS 4.22, padahal maksimal 4.00. |Target tidak bisa dicapai: butuh IPS 4.22, padahal maksimal 4.00.|Pass|
| T33 | R6 | UC-06 | `7  → 3.9 → 20 → 12` | Butuh IPS minimal 3.93 (rata-rata selama 12 semester, 240 SKS) |Butuh IPS minimal 3.93 (rata-rata selama 12 semester, 240 SKS)| Pass|
| T34 | R6 | UC-06 | `7 → 5` | Harus antara 0 dan 4, ditanya lagi. |Harus antara 0 dan 4, ditanya lagi|Pass|
| T35 | R6 | UC-06 | `7` saat data kosong | Belum ada mata kuliah. Tambahkan dulu lewat menu 1. |Belum ada mata kuliah. Tambahkan dulu lewat menu 1.|Pass|
| T36 | R6 | UC-06 | `7 → 3,6 → 20 → 1 ` | Diterima sebagai 3.6, hasil sama dengan T31. | Diterima sebagai 3.6, hasil sama dengan T31.|Pass|
| T40 | NF2 | — | `1 → 3 → Kimia → 2 → C`, lalu Ctrl+C. Buka aplikasi lagi, pilih `6`. | IPK: 3.37 (19 SKS dari 3 semester). |IPK: 3.37 (19 SKS dari 3 semester).|Pass|

Catatan diterima. (13 Desember 2026 dengan persetujuan Gadhiza. Perubahan tertampil di bawah)


## Perubahan Desain Hasil Testing

Pada T47, satu data rusak (SKS 9) membuat seluruh data tidak dimuat. Kode sudah sesuai aturan yang disepakati di use case 3.4, jadi ini **bukan bug**, tetapi aturan yang kurang ramah bagi pengguna. Dari catatan di atas, aturan diubah pada 14 Desember 2026. T47 dan T48 pada Run 1 Pass terhadap aturan lama, dan dijalankan ulang di Run 2 dengan expected baru.

| Hal | Sebelum | Sesudah |
| --- | ------- | ------- |
| Satu data tidak valid (misalnya SKS 9) | Seluruh file dibuang, app mulai kosong | Hanya data itu yang dilewati, data lain tetap dimuat |
| Id kembar | Seluruh file dibuang | Data pertama dipakai, data kedua dianggap rusak |
| Pesan | "Peringatan: data tersimpan tidak bisa dibaca. Aplikasi dimulai dengan data kosong." | "Peringatan: N data tersimpan tidak bisa dibaca dan dilewati." |
| Isi `nilai_rusak.json` | Seluruh isi file lama | Hanya data yang dilewati |
| Pesan cadangan | "Data lama yang rusak sudah dicadangkan." | "Data yang rusak sudah dicadangkan." |
| File tidak bisa dibaca sama sekali (bukan JSON/list) | Mulai kosong, seluruh file dicadangkan | Tidak berubah |

Bagian yang diubah: `keadaan`, `muat_data`, dan `simpan_data` di `src/ipkalc.py`; use case 3.4; design 4.2.

## Sprint 1 — Test Cases (Run 2, setelah perubahan desain)

Penguji: Deborah

Sebelum tiap tes: kembalikan `src/nilai.json` ke data awal dan hapus semua `src/nilai_rusak*.json`.

| ID | Req | UC | Input | Expected | Actual | Result |
| -- | --- | -- | ----- | -------- | ------ | ------ |
| T39 (ulang) | R7, NF1 | — | Isi `src/nilai.json` dengan `{rusak`, buka app | Peringatan: data tersimpan tidak bisa dibaca. Aplikasi dimulai dengan data kosong. Isi file tidak berubah | Peringatan: data tersimpan tidak bisa dibaca. Aplikasi dimulai dengan data kosong. | <img width="726" height="516" alt="image" src="https://github.com/user-attachments/assets/be9f6d71-b7c9-4cfc-9806-1ae34aecd7d8" /> |
| T47 (ulang) | R7 | — | Ubah SKS Kalkulus 1 di `src/nilai.json` menjadi `9`, buka app, lalu `2 → (Enter)` | Peringatan: 1 data tersimpan tidak bisa dibaca dan dilewati. Tabel 4 matkul, Total: 4 matkul, 14 SKS | Peringatan: 1 data tersimpan tidak bisa dibaca dan dilewati. Tabel 4 matkul, Total: 4 matkul, 14 SKS | <img width="1090" height="548" alt="image" src="https://github.com/user-attachments/assets/8292a81c-8fcf-4b3f-920c-91eb31c6efab" /> <img width="754" height="298" alt="image" src="https://github.com/user-attachments/assets/979f8352-edf0-4344-97a7-9dba857c0eb5" /> |
| T48 (ulang) | R7 | — | Lanjutan T47: `1 → 1 → Kimia Dasar → 2 → B` | Data yang rusak sudah dicadangkan. Matkul 3 ditambahkan: Kimia Dasar (semester 1, 2 SKS, B). `nilai.json` berisi 5 matkul, `nilai_rusak.json` hanya berisi Kalkulus 1 |  Data yang rusak sudah dicadangkan. Matkul 3 ditambahkan: Kimia Dasar (semester 1, 2 SKS, B). `nilai.json` berisi 5 matkul, `nilai_rusak.json` hanya berisi Kalkulus 1 | <img width="916" height="548" alt="image" src="https://github.com/user-attachments/assets/0b418eac-b30b-4fc4-8ba5-41c54ddf30df" /> <img width="622" height="538" alt="image" src="https://github.com/user-attachments/assets/ae06dba5-0b65-4332-a1e1-ca190849fd58" /> <img width="898" height="994" alt="image" src="https://github.com/user-attachments/assets/669ae62a-1c95-4bb4-803b-da724fbc90a3" /> |
| T49 (ulang) | R7, NF1 | — | `chmod a-w src`, buka app, `1 → 3 → Kimia Dasar → 2 → B`. Setelah selesai `chmod u+w src` | Gagal menyimpan data. Perubahan tidak disimpan, silakan coba lagi. | Gagal menyimpan data. Perubahan tidak disimpan, silakan coba lagi. | <img width="1164" height="228" alt="image" src="https://github.com/user-attachments/assets/ea690d40-4bfb-4c2b-b3a5-98068b589c72" /> |
| T50 | R7 | — | Tambahkan data ke-6 di `nilai.json` dengan id `2` (misalnya Basis Data, semester 2, 2 SKS, B), buka app, `2 → (Enter)` | Peringatan: 1 data tersimpan tidak bisa dibaca dan dilewati. Total: 5 matkul, 17 SKS (data id 2 yang pertama dipakai) | | <img width="1530" height="1578" alt="image" src="https://github.com/user-attachments/assets/c4999838-7648-4e87-80d8-82d7fd7aaba7" /> <img width="1000" height="768" alt="image" src="https://github.com/user-attachments/assets/5044a3c3-bf8c-4919-8a97-bb30e1df1464" /> |
| T51 | R7 | — | Tambahkan elemen `"sampah"` ke dalam list di `nilai.json`, buka app, `2 → (Enter)` | Peringatan: 1 data tersimpan tidak bisa dibaca dan dilewati. Total: 5 matkul, 17 SKS | Peringatan: 1 data tersimpan tidak bisa dibaca dan dilewati. Total: 5 matkul, 17 SKS | <img width="2072" height="1676" alt="image" src="https://github.com/user-attachments/assets/22d7fbc6-bcfc-48a5-baf3-f414daac4a12" /> <img width="1844" height="1548" alt="image" src="https://github.com/user-attachments/assets/d0b501ea-3f6d-4281-95cf-976cd1b35378" /> |
| T52 | R7 | — | Lanjutan T48: `1 → 3 → Basis Data → 2 → AB` | Matkul 6 ditambahkan: Basis Data (semester 3, 2 SKS, AB). Tidak ada pesan cadangan lagi. `nilai_rusak.json` tetap hanya berisi Kalkulus 1 dan tidak ada file `nilai_rusak_*.json` baru | Matkul 6 ditambahkan: Basis Data (semester 3, 2 SKS, AB). Tidak ada pesan cadangan lagi. `nilai_rusak.json` tetap hanya berisi Kalkulus 1 dan tidak ada file `nilai_rusak_*.json` baru | <img width="860" height="578" alt="image" src="https://github.com/user-attachments/assets/33297348-43f2-42dc-b9c5-d98da14a83b0" /> |
| T53 | R7 | — | Seperti T47, lalu langsung `0` tanpa menambah apa pun | Keluar. Data sudah tersimpan. `nilai_rusak.json` tidak dibuat dan `nilai.json` tidak berubah (SKS Kalkulus 1 masih 9) | | <img width="906" height="434" alt="image" src="https://github.com/user-attachments/assets/f8901954-7f27-4e77-9375-c7e499af7a2e" />
| T53 | R7 | — | Seperti T47, lalu langsung `0` tanpa menambah apa pun | Keluar. Data sudah tersimpan. `nilai_rusak.json` tidak dibuat dan `nilai.json` tidak berubah (SKS Kalkulus 1 masih 9) | Keluar. Data sudah tersimpan. `nilai_rusak.json` tidak dibuat dan `nilai.json` tidak berubah (SKS Kalkulus 1 masih 9)  | <img width="906" height="434" alt="image" src="https://github.com/user-attachments/assets/f8901954-7f27-4e77-9375-c7e499af7a2e" /> |

## Sprint 2 — Test Cases (Run 1)

**Penguji:** Deborah menguji fitur Gadhiza (ubah, IPS), Gadhiza menguji fitur Deborah (IPK, target).
Pada proses pengerjaan, terdapat perubahan lanjutan yang terlanjur digabungkan sebelum pengujian Sprint 2 Run 1 didokumentasikan. Karena itu, untuk memastikan hasil pengujian sesuai dengan implementasi pada tahap tersebut, pengujian dilakukan kembali menggunakan versi kode sebelum perubahan lanjutan dimasukkan.

Dengan begitu, hasil testing tetap mengacu pada versi implementasi yang sesuai dengan Sprint 2 Run 1, bukan pada kode yang sudah mengalami perubahan berikutnya.

**Tanggal:** ...

| ID | Req | UC | Input | Expected | Actual | Result |
|:---|:---|:---|:---|:---|:---|:---|
| T14 | R8 | UC-07 | `3 → 5 → (Enter) → (Enter) → (Enter) → B → y` | Perubahan: Nilai BC → B, lalu Matkul 5 diubah: Aljabar Linear (semester 2, 3 SKS, B). |Perubahan: Nilai BC → B, lalu Matkul 5 diubah: Aljabar Linear (semester 2, 3 SKS, B).|Pass|
| T15 | R8 | UC-07 | `3 → 99` | Matkul nomor 99 tidak ditemukan, ditanya lagi. | Matkul nomor 99 tidak ditemukan, ditanya lagi.|Pass|
| T16 | R8 | UC-07 | `3 → 1 →` lalu `(Enter)` empat kali | Tidak ada perubahan. |Tidak ada perubahan. |Pass|
| T17 | R8 | UC-07 | `3 → 5 → 1 → Kalkulus 1 → (Enter) → (Enter)` | Gagal: Kalkulus 1 sudah ada di semester 1. Tidak ada yang diubah. |Gagal: Kalkulus 1 sudah ada di semester 1. Tidak ada yang diubah.|Pass|
| T18 | R8 | UC-07 | `3 → 5 → (Enter) → (Enter) → 9` | Harus antara 1 dan 6, ditanya lagi. |Harus antara 1 dan 6, ditanya lagi.|Pass|
| T19 | R8 | UC-07 | `3 → 5 → (Enter) → (Enter) → (Enter) → A → n` | Batal mengubah. Data tetap. |Batal mengubah. Data tetap.|Pass|
| T20 | R8 | UC-07 | `3` saat data kosong | Belum ada mata kuliah. Tambahkan dulu lewat menu 1. |Belum ada mata kuliah. Tambahkan dulu lewat menu 1.|Pass|
| T26 | R4, NF4 | UC-04 | `5 → 1` | IPS semester 1: 3.50 (10 SKS). |IPS semester 1: 3.50 (10 SKS).|Pass|
| T27 | R4, NF4 | UC-04 | `5 → 2` | IPS semester 2: 3.57 (7 SKS). |IPS semester 2: 3.57 (7 SKS).|Pass|
| T28 | R4 | UC-04 | `5 → 5` | Tidak ada data di semester 5. |Tidak ada data di semester 5.|Pass|
| T29 | R5 | UC-05 | `6` saat data kosong | Belum ada mata kuliah. Tambahkan dulu lewat menu 1. |Belum ada mata kuliah. Tambahkan dulu lewat menu 1. |Pass|
| T30 | R5, NF4 | UC-05 | `6` | IPK: 3.53 (17 SKS dari 2 semester). |IPK: 3.53 (17 SKS dari 2 semester).|Pass|
| T31 | R6, NF4 | UC-06 | `7 → 3.6 → 20→ 1 ` | Butuh IPS minimal 3.66 (semester depan, 20 SKS), minimal harus A. |Butuh IPS minimal 3.66 (semester depan, 20 SKS), minimal harus A.|Pass|
| T32 | R6 | UC-06 | `7  → 3.9 → 20 → 1` | Target tidak bisa dicapai: butuh IPS 4.22, padahal maksimal 4.00. |Target tidak bisa dicapai: butuh IPS 4.22, padahal maksimal 4.00.|Pass|
| T33 | R6 | UC-06 | `7  → 3.9 → 20 → 12` | Butuh IPS minimal 3.93 (rata-rata selama 12 semester, 240 SKS) |Butuh IPS minimal 3.93 (rata-rata selama 12 semester, 240 SKS)| Pass|
| T34 | R6 | UC-06 | `7 → 5` | Harus antara 0 dan 4, ditanya lagi. |Harus antara 0 dan 4, ditanya lagi| |
| T35 | R6 | UC-06 | `7` saat data kosong | Belum ada mata kuliah. Tambahkan dulu lewat menu 1. |Belum ada mata kuliah. Tambahkan dulu lewat menu 1.|Pass|
| T36 | R6 | UC-06 | `7 → 3,6 → 20 → 1 ` | Diterima sebagai 3.6, hasil sama dengan T31. | Diterima sebagai 3.6, hasil sama dengan T31.|Pass|
| T40 | NF2 | — | `1 → 3 → Kimia → 2 → C`, lalu Ctrl+C. Buka aplikasi lagi, pilih `6`. | IPK: 3.37 (19 SKS dari 3 semester). |IPK: 3.37 (19 SKS dari 3 semester).|Pass|



## Sprint 2 — Run 2 (Setelah Perubahan)

Pengujian ulang dilakukan setelah perubahan desain dan implementasi fitur UC-06 (Simulasi Target IPK).

| ID  | Perubahan yang Dilakukan | Input | Expected | Actual | Result |
|-----|--------------------------|-------|----------|--------|--------|
| T31 | Menambahkan pilihan mode target semester depan | `7 → 1 → 3.6 → 20` | Butuh IPS minimal 3.74 (semester depan, 20 SKS), minimal harus A | Butuh IPS minimal 3.74 (semester depan, 20 SKS), minimal harus A | <img width="988" height="616" alt="image" src="https://github.com/user-attachments/assets/a5cd6325-e400-461e-bc52-52ccbf7fa666" /> |
| T32 | Menambahkan pilihan mode target semester depan | `7 → 1 → 3.9 → 20` | Target tidak bisa dicapai: butuh IPS 4.29, padahal maksimal 4.00. |  Target tidak bisa dicapai: butuh IPS 4.29, padahal maksimal 4.00.  | <img width="1010" height="532" alt="image" src="https://github.com/user-attachments/assets/6c2f1435-926d-4822-815e-aa43c4064cfb" /> |
| T33 | Mengubah input jumlah semester menjadi total SKS kelulusan | `7 → 2 → 3.9 → 97` | Butuh rata-rata IPS minimal 4.00 dari sisa 80 SKS sampai lulus. | Butuh rata-rata IPS minimal 4.00 dari sisa 80 SKS sampai lulus. | <img width="1008" height="536" alt="image" src="https://github.com/user-attachments/assets/b1ce5912-338b-4eb0-81ed-8b64488db863" /> |
| T34 | Menyesuaikan alur input validasi target dengan pilihan mode | `7 → 1 → 5` | Harus antara 0 dan 4, ditanya lagi. |  Harus antara 0 dan 4, ditanya lagi | <img width="874" height="564" alt="image" src="https://github.com/user-attachments/assets/a200bb14-a9fd-4f06-a09c-bb402654a7df" /> |
| T36 | Menyesuaikan alur input target desimal dengan pilihan mode | `7 → 1 → 3,6 → 20` | Diterima sebagai 3.6, hasil sama dengan T31. | Diterima sebagai 3.6, hasil sama dengan T31. | <img width="978" height="562" alt="image" src="https://github.com/user-attachments/assets/4723b26a-d40f-43ca-ac7f-49936b91671f" /> |
| T50 | Menambahkan pengujian nilai default total SKS kelulusan | `7 → 2 → 3.6 → (Enter)` | Total SKS kelulusan menggunakan nilai bawaan 144. Butuh rata-rata IPS minimal 3.63 dari sisa 127 SKS sampai lulus. | Total SKS kelulusan menggunakan nilai bawaan 144. Butuh rata-rata IPS minimal 3.63 dari sisa 127 SKS sampai lulus. | <img width="970" height="524" alt="image" src="https://github.com/user-attachments/assets/728bd73a-7781-4ee1-8c04-646d2d49db85" /> |
				
Ringkasan
* Jumlah test case: 50
* Run 1: ... pass, ... fail.
* Run 2: all pass 
* T41 (NF3, menjalankan app di laptop lain hanya dengan mengikuti README) dijalankan pada tahap akhir: ...

