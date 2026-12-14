# Design: IPKalc

Dokumen ini menjelaskan rancangan IPKalc berdasarkan requirements pada `02_requirements.md` dan use case pada `03_use_case/use_cases.md`.

## 1. Menu

Aplikasi menggunakan menu bernomor. Mahasiswa mengetik nomor menu, lalu menjawab pertanyaan satu per satu. Urutan menu mengikuti pola CRUD (tambah, lihat, ubah, hapus), lalu fitur perhitungan.

| No | Fitur               | Yang ditanyakan                                             | Use Case | Requirement |
| -: | ------------------- | ----------------------------------------------------------- | -------- | ----------- |
|  1 | Tambah mata kuliah  | Semester, nama, SKS, nilai                                  | UC-01    | R1, R7      |
|  2 | Lihat daftar        | Semester (Enter = semua)                                    | UC-02    | R2          |
|  3 | Ubah mata kuliah    | Nomor, lalu semester, nama, SKS, nilai baru, konfirmasi y/n | UC-07    | R8, R7      |
|  4 | Hapus mata kuliah   | Nomor, konfirmasi y/n                                       | UC-03    | R3, R7      |
|  5 | Hitung IPS          | Semester                                                    | UC-04    | R4, NF4     |
|  6 | Hitung IPK          | (tidak ada)                                                 | UC-05    | R5, NF4     |
|  7 | Simulasi target IPK | Mode simulasi, target IPK, lalu SKS semester depan atau total SKS kelulusan                   | UC-06    | R6, NF4     |
|  0 | Keluar              | (tidak ada)                                                 | –        | –           |

R7 dikembangkan pada Sprint 1 sebagai mekanisme penyimpanan dan pemuatan data, kemudian digunakan kembali oleh UC-07 pada Sprint 2.

Tampilan menu utama:

```text
=== IPKalc ===
1. Tambah mata kuliah
2. Lihat daftar
3. Ubah mata kuliah
4. Hapus mata kuliah
5. Hitung IPS
6. Hitung IPK
7. Simulasi target IPK
0. Keluar
Pilih menu:
```

- Pilihan di luar 0–7, bukan angka, atau Enter kosong menampilkan "Pilihan tidak ada. Ketik angka 0-7." lalu menu ditanyakan lagi.
- Menu `0` menampilkan "Keluar. Data sudah tersimpan." lalu aplikasi berhenti.
- Ctrl+C juga ditangani sebagai proses keluar secara normal dan menampilkan pesan yang sama.
- Setelah setiap fitur selesai atau dibatalkan, aplikasi kembali ke menu utama.

### 1.1 Tampilan Tabel

Menu 2, 3, dan 4 menampilkan tabel mata kuliah dengan kolom No, Smt, Mata Kuliah, SKS, dan Nilai. Baris diurutkan berdasarkan semester dari terkecil ke terbesar, kemudian ID dari terkecil ke terbesar dalam semester yang sama. Di bawah tabel ditampilkan baris total, misalnya "Total: 5 matkul, 17 SKS".

```text
No  Smt  Mata Kuliah          SKS  Nilai
 1    1  Kalkulus 1             3  A
 2    1  Dasar Pemrograman      4  AB
 3    1  Fisika 1               3  B
 4    2  Struktur Data          4  A
 5    2  Aljabar Linear         3  BC
Total: 5 matkul, 17 SKS
```

Kolom No merupakan nomor urut pada tabel, bukan ID yang disimpan dalam nilai.json. Nomor dimulai dari 1 dan diberikan secara berurutan setiap kali tabel ditampilkan. ID internal setiap mata kuliah tetap digunakan untuk mengidentifikasi data.

Jika ada mata kuliah yang dihapus, nomor mata kuliah setelahnya otomatis menyesuaikan. Contohnya, jika mata kuliah nomor 4 dihapus, mata kuliah yang sebelumnya bernomor 5 akan menjadi nomor 4.

Nomor urut juga diperbarui apabila penambahan atau perubahan semester menyebabkan posisi mata kuliah pada tabel berubah.

Nomor yang ditampilkan digunakan sebagai acuan untuk memilih mata kuliah pada menu ubah dan hapus. Aturan penyimpanan data dijelaskan pada bagian Format Data.

## 2. Perilaku Input

Setiap pertanyaan diulang sampai jawabannya valid. Spasi di awal dan akhir jawaban selalu dibuang sebelum diperiksa. Input yang hanya berisi spasi dianggap sebagai input kosong.

### 2.1 Isian dan Validasi

| Isian             | Teks pertanyaan                | Aturan                                                                    | Pesan jika salah                                                                       |
| ----------------- | ------------------------------ | ------------------------------------------------------------------------- | -------------------------------------------------------------------------------------- |
| Semester          | `Semester (1-14): `            | Bilangan bulat 1–14                                                       | Bukan angka: "Harus berupa angka bulat". Di luar batas: "Harus antara 1 dan 14"        |
| Nama mata kuliah  | `Nama mata kuliah: `           | Tidak kosong dan tidak sama dengan mata kuliah lain di semester yang sama | "Kalkulus 1 sudah ada di semester 1"                                                   |
| SKS               | `SKS (1-6): `                  | Bilangan bulat 1–6                                                        | Bukan angka: "Harus berupa angka bulat". Di luar batas: "Harus antara 1 dan 6"         |
| Nilai             | `Nilai (A/AB/B/BC/C/D/E): `    | Salah satu huruf pada skala nilai                                         | "Nilai harus salah satu dari: A, AB, B, BC, C, D, E"                                   |
| Nomor mata kuliah | `Nomor matkul: `               | Bilangan bulat yang tersedia pada tabel saat itu                          | Bukan angka: "Harus berupa angka bulat". Tidak ada: "Matkul nomor 99 tidak ditemukan"  |
| Konfirmasi        | Lihat UC-03 dan UC-07          | `y` atau `n`                                                              | "Ketik y atau n"                                                                       |
| Pilihan mode simulasi | `Pilih (1/2): ` | Bilangan bulat 1–2. 1 untuk target semester depan, 2 untuk target sampai lulus. | Bukan angka: "Harus berupa angka bulat". Di luar batas: "Harus antara 1 dan 2". |
| Target IPK | `Target IPK (0-4): ` | Angka 0–4. Koma diterima sebagai pemisah desimal. | Bukan angka: "Harus berupa angka, contoh: 3.50". Di luar batas: "Harus antara 0 dan 4". |
| SKS semester depan | `SKS semester depan (1-24): ` | Bilangan bulat 1–24. | Bukan angka: "Harus berupa angka bulat". Di luar batas: "Harus antara 1 dan 24". |
| Total SKS kelulusan | `Total SKS untuk lulus (1-200) [144]: ` | Bilangan bulat 1–200 dan harus lebih besar daripada SKS yang sudah ditempuh. Enter kosong menggunakan nilai default 144. | Bukan angka: "Harus berupa angka bulat". Di luar batas: "Harus antara 1 dan 200". Jika tidak lebih besar dari SKS sekarang, aplikasi menampilkan jumlah SKS saat ini dan total SKS kelulusan. |

Ketentuan tambahan:

- **Nilai huruf** tidak membedakan huruf besar/kecil. Input `ab` disimpan sebagai `AB`.
- **Target IPK** menerima koma sebagai pemisah desimal. Input `3,6` dibaca sebagai 3.6.
- **Konfirmasi** tidak membedakan huruf besar/kecil, jadi `Y` dan `N` juga diterima.
- **Nama mata kuliah** disimpan setelah spasi berlebih di tengah nama dirapikan menjadi satu spasi. Pengecekan nama ganda tidak membedakan huruf besar/kecil dan mengabaikan spasi berlebih.
- Pilihan mode menggunakan angka 1 atau 2.
- SKS semester depan hanya ditanyakan pada mode target semester depan.
- Total SKS kelulusan hanya ditanyakan pada mode target sampai lulus.
- Total SKS kelulusan menggunakan nilai default 144 apabila pengguna menekan Enter kosong.

### 2.2 Arti Enter Kosong

| Pertanyaan | Enter kosong berarti |
|---|---|
| Pilih menu | Bukan pilihan: "Pilihan tidak ada. Ketik angka 0-7." |
| Semua isian di menu 1 dan 5 | Batal: "Dibatalkan, kembali ke menu." |
| Pilihan mode simulasi di menu 7 | Batal: kembali ke menu utama. |
| Target IPK di menu 7 | Batal: "Dibatalkan, kembali ke menu." |
| SKS semester depan di menu 7 | Batal: "Dibatalkan, kembali ke menu." |
| Total SKS kelulusan di menu 7 | Menggunakan nilai default 144 SKS. |
| Semester di menu 2 | Tampilkan semua semester. |
| Nomor mata kuliah di menu 3 dan 4 | Batal: "Dibatalkan, kembali ke menu." |
| Semester, nama, SKS, dan nilai baru di menu 3 | Isi lama dipakai (tidak diubah). |
| Konfirmasi y/n di menu 3 dan 4 | Batal: "Batal mengubah." atau "Batal menghapus." |

### 2.3 Isian pada Menu Ubah

Pada menu 3, isi lama ditampilkan di dalam tanda kurung siku setelah teks pertanyaan, misalnya `SKS (1-6) [3]: `. Enter kosong mempertahankan isi lama. Isian yang diganti tetap diperiksa dengan aturan yang sama seperti bagian 2.1.

Setelah mahasiswa memilih nomor mata kuliah:

1. Aplikasi menanyakan semester, nama, SKS, dan nilai baru secara berurutan. Setiap pertanyaan menampilkan nilai lama sebagai petunjuk.
2. Jika mahasiswa menekan Enter pada suatu isian, nilai lama tetap digunakan.
3. Jika tidak ada isian yang berubah, aplikasi menampilkan "Tidak ada perubahan." dan kembali ke menu.
4. Jika kombinasi semester dan nama baru sama dengan mata kuliah lain, aplikasi menampilkan "Gagal: Kalkulus 1 sudah ada di semester 1. Tidak ada yang diubah." dan kembali ke menu. Mata kuliah yang sedang diubah tidak dibandingkan dengan dirinya sendiri.
5. Jika seluruh isian valid, aplikasi menampilkan ringkasan perubahan, satu baris untuk setiap isian yang berubah, misalnya "Perubahan: Nilai BC -> B".
6. Aplikasi meminta konfirmasi "Simpan perubahan? (y/n)".
7. Jika mahasiswa memasukkan `y`, aplikasi menyimpan perubahan ke `nilai.json`.
8. Jika mahasiswa memasukkan `n` atau menekan Enter kosong, aplikasi menampilkan "Batal mengubah." dan mempertahankan data lama.

## 3. Skala Nilai dan Rumus

### 3.1 Skala Nilai

Skala nilai mengikuti skala ITS:

| Huruf |  A |  AB |  B |  BC |  C |  D |  E |
| ----- | -: | --: | -: | --: | -: | -: | -: |
| Bobot |  4 | 3.5 |  3 | 2.5 |  2 |  1 |  0 |

### 3.2 IPS dan IPK

IPS dan IPK menggunakan rumus yang sama. IPS dihitung dari mata kuliah pada satu semester, sedangkan IPK dihitung dari seluruh mata kuliah.

$$
IP = \frac{\sum (SKS_i \times bobot_i)}{\sum SKS_i}
$$

Hasil perhitungan ditampilkan dengan 2 angka di belakang koma menggunakan pembulatan biasa. Perhitungan internal tetap menggunakan nilai sebelum pembulatan agar hasil perhitungan berikutnya tidak terpengaruh oleh pembulatan tampilan.

Jika tidak ada mata kuliah yang dihitung, perhitungan tidak dilakukan agar tidak terjadi pembagian dengan nol, dan aplikasi menampilkan pesan sesuai use case.

Contoh dengan data awal pada use case:

| Perhitungan    |             Total poin | Total SKS | Hasil |
| -------------- | ---------------------: | --------: | ----: |
| IPS semester 1 | 3×4 + 4×3.5 + 3×3 = 35 |        10 |  3.50 |
| IPS semester 2 |     4×4 + 3×2.5 = 23.5 |         7 |  3.36 |
| IPK            |       35 + 23.5 = 58.5 |        17 |  3.44 |

### 3.3 Simulasi Target IPK

Fitur simulasi target IPK digunakan untuk menghitung IPS minimum yang harus diperoleh mahasiswa agar mencapai target IPK kumulatif.

Aplikasi menyediakan dua mode simulasi:

**1. Target Semester Depan**

Mahasiswa memasukkan target IPK yang ingin dicapai dan jumlah SKS yang akan diambil pada semester berikutnya. Jumlah SKS yang dimasukkan harus berada pada rentang 1–24 SKS.

Pada mode ini, IPS minimum merupakan IPS yang harus dicapai pada semester berikutnya agar IPK kumulatif mencapai target.

**2. Target Sampai Lulus**

Mahasiswa memasukkan target IPK yang ingin dicapai dan total SKS yang direncanakan untuk menyelesaikan perkuliahan.

Total SKS kelulusan harus berada pada rentang 1–200 SKS dan harus lebih besar daripada total SKS yang sudah ditempuh.

Jika pengguna menekan Enter kosong pada input total SKS kelulusan, aplikasi menggunakan nilai default 144 SKS.

Jumlah SKS yang masih harus ditempuh dihitung menggunakan rumus:

$$
SKS_{depan} = TotalSKS_{lulus} - SKS_{sekarang}
$$

**Rumus Perhitungan**

Untuk kedua mode, IPS minimum dihitung menggunakan rumus:

$$
IPS_{min} =
\frac{
target \times (SKS_{sekarang} + SKS_{depan})
- poin_{sekarang}
}{
SKS_{depan}
}
$$

Keterangan:

- $target$ adalah IPK kumulatif yang ingin dicapai mahasiswa.
- $SKS_{sekarang}$ adalah total SKS dari seluruh mata kuliah yang sudah tercatat.
- $poin_{sekarang}$ adalah total poin nilai yang sudah diperoleh, yaitu jumlah perkalian bobot nilai dengan SKS setiap mata kuliah.
- $SKS_{depan}$ adalah total SKS yang masih harus ditempuh.
- $TotalSKS_{lulus}$ adalah total SKS yang direncanakan untuk menyelesaikan perkuliahan.
- $IPS_{min}$ adalah IPS minimum yang harus dicapai pada SKS yang tersisa.

Pada mode target semester depan, $IPS_{min}$ merupakan IPS minimum yang harus dicapai pada semester berikutnya.

Pada mode target sampai lulus, $IPS_{min}$ merupakan rata-rata IPS minimum yang harus dicapai selama seluruh sisa masa perkuliahan.

**Pembulatan**

Nilai $IPS_{min}$ dibulatkan ke atas menjadi dua angka desimal karena merupakan batas minimum yang harus dicapai.

Contohnya, 3.735 dibulatkan menjadi 3.74, bukan 3.73, agar nilai yang ditampilkan tidak berada di bawah kebutuhan sebenarnya.

Perhitungan simulasi menggunakan tipe `Decimal` dari standard library Python untuk menghindari kesalahan presisi bilangan desimal.

Pembulatan ke atas dilakukan menggunakan `ROUND_CEILING` pada dua angka desimal.

**Kondisi Hasil Simulasi**

| Kondisi | Hasil yang Ditampilkan |
|---|---|
| $IPS_{min}$ > 4 | Target tidak bisa dicapai. Aplikasi menampilkan IPS yang dibutuhkan dan IPK tertinggi yang masih mungkin dicapai. |
| $IPS_{min}$ ≤ 0 | "Target sudah pasti tercapai, berapa pun nilai yang didapat nanti." |
| $0 < IPS_{min} \leq 4$ pada mode semester depan | IPS minimal, jumlah SKS semester depan, huruf minimal, dan contoh kombinasi nilai. |
| $0 < IPS_{min} \leq 4$ pada mode sampai lulus | Rata-rata IPS minimal dari seluruh sisa SKS dan contoh kombinasi nilai. |

**Huruf Minimal**

Huruf minimal hanya ditampilkan pada mode target semester depan.

Huruf minimal merupakan huruf dengan bobot terkecil yang masih lebih besar atau sama dengan nilai $IPS_{min}$ sebelum pembulatan tampilan.

Contohnya, jika IPS minimum adalah 3.735, aplikasi menampilkan huruf A karena bobot AB (3.5) masih berada di bawah kebutuhan tersebut.

Huruf ini menunjukkan nilai aman apabila seluruh mata kuliah semester depan memperoleh huruf yang sama.

**Contoh Perhitungan**

Dengan data awal pada use case:

- Total SKS: 17
- Total poin: 58.5
- IPK: 3.44

| Mode | Target | Input SKS | Perhitungan | Hasil |
|---|---:|---:|---|---|
| Semester depan | 3.60 | 20 SKS | (3.60 × 37 − 58.5) ÷ 20 = 3.735 | 3.74, minimal A |
| Semester depan | 3.90 | 20 SKS | (3.90 × 37 − 58.5) ÷ 20 = 4.29 | Tidak bisa dicapai |
| Sampai lulus | 3.90 | Total 97 SKS, sisa 80 SKS | (3.90 × 97 − 58.5) ÷ 80 = 3.9975 | 4.00 rata-rata |

## 4. Penanganan Error

Penanganan error dibagi menjadi dua lapis. Error yang sudah diduga ditangani di tempat terjadinya dengan pesan yang jelas. Error yang belum diduga ditangkap oleh jaring pengaman agar aplikasi dapat kembali berjalan setelah terjadi kesalahan (NF1).

### 4.1 Error yang Sudah Diduga

| Jenis                | Contoh                                   | Penanganan                                                          |
| -------------------- | ---------------------------------------- | ------------------------------------------------------------------- |
| Format input salah   | SKS `abc`, target `tiga`                 | Pesan, lalu ditanya lagi                                            |
| Input di luar batas  | Semester `0`, SKS `9`, target `5`        | Pesan, lalu ditanya lagi                                            |
| Pilihan tidak valid  | Nilai `F`, menu `8`, konfirmasi `x`      | Pesan, lalu ditanya lagi                                            |
| Aturan dilanggar     | Nama ganda, nomor tidak ada              | Pesan sesuai use case                                               |
| Data kosong          | IPK tanpa data                           | Pesan, perhitungan tidak dilakukan                                  |
| File data bermasalah | `nilai.json` rusak atau bukan teks UTF-8 | Peringatan, mulai dengan data kosong (bagian 4.2)                   |
| Batal                | Enter kosong saat ditanya                | Kembali ke menu atau menggunakan nilai bawaan sesuai ketentuan      |
| Keluar               | Menu `0`, Ctrl+C, atau Ctrl+D                     | "Keluar. Data sudah tersimpan.", lalu aplikasi berhenti dengan rapi |

Untuk mendukung NF2, setiap perubahan data yang berhasil harus disimpan sebelum aplikasi menampilkan pesan keberhasilan.

Penyimpanan menggunakan file sementara pada direktori yang sama dengan `nilai.json`. Setelah penulisan data ke file sementara berhasil diselesaikan, file tersebut menggantikan `nilai.json` menggunakan `os.replace()` dari standard library Python.

Jika pencadangan data rusak gagal atau proses penulisan file sementara maupun penggantian `nilai.json` gagal, aplikasi menampilkan pesan:

"Gagal menyimpan data. Perubahan tidak disimpan, silakan coba lagi."

Perubahan tidak boleh dilaporkan sebagai berhasil dan data terakhir yang berhasil disimpan harus tetap dipertahankan.

Dengan mekanisme file sementara dan `os.replace()`, file `nilai.json` sebelumnya tidak tertimpa oleh file sementara yang belum selesai ditulis.

Ctrl+C ditangani secara terpisah menggunakan `KeyboardInterrupt`, bukan dianggap sebagai error tak terduga yang perlu dicatat ke `error.log`.

### 4.2 File Data Rusak

Jika `nilai.json` belum tersedia saat aplikasi dibuka, aplikasi dimulai dengan data kosong.

Jika `nilai.json` tidak bisa dibaca sama sekali, misalnya karena format JSON rusak, file bukan teks UTF-8 yang valid, atau isinya bukan daftar mata kuliah, aplikasi menampilkan:

"Peringatan: data tersimpan tidak bisa dibaca. Aplikasi dimulai dengan data kosong."

File lama tidak langsung diubah saat proses pemuatan data.

Sebelum penyimpanan pertama setelah kondisi tersebut, seluruh isi file lama disalin ke file cadangan `nilai_rusak.json`. Setelah pencadangan berhasil, aplikasi menampilkan:

"Data yang rusak sudah dicadangkan."

Jika `nilai_rusak.json` sudah tersedia, aplikasi menggunakan nama cadangan dengan tambahan waktu kejadian agar file cadangan sebelumnya tidak tertimpa.

Jika file JSON dapat dibaca sebagai daftar, tetapi terdapat beberapa data mata kuliah yang tidak valid, aplikasi hanya melewati data yang rusak dan tetap memuat data yang valid.

Contoh data yang dianggap tidak valid meliputi:
- Data bukan berbentuk objek/dictionary.
- ID tidak tersedia, bukan bilangan bulat positif, atau merupakan ID duplikat.
- Semester berada di luar rentang 1–14.
- SKS berada di luar rentang 1–6.
- Nilai huruf tidak termasuk A, AB, B, BC, C, D, atau E.
- Nama mata kuliah kosong atau bukan teks.

Jika terdapat data yang dilewati, aplikasi menampilkan:

"Peringatan: N data tersimpan tidak bisa dibaca dan dilewati."

Nilai N merupakan jumlah data yang dilewati.

Untuk ID duplikat, data pertama yang valid digunakan, sedangkan data berikutnya dianggap rusak.

Sebelum penyimpanan pertama setelah pemuatan data tersebut, hanya data yang dilewati yang ditulis ke file cadangan. Data valid tetap dipertahankan dalam `nilai.json`.

Jika proses pencadangan gagal, aplikasi tidak melanjutkan penyimpanan data baru dan menampilkan pesan kegagalan penyimpanan.
### 4.3 Error Tak Terduga

Error yang lolos dari penanganan di atas ditangkap oleh jaring pengaman menggunakan `Exception`. Jaring pengaman mencakup proses inisialisasi aplikasi, termasuk pemuatan data, serta loop menu utama.

Jika terjadi error tak terduga, aplikasi menampilkan pesan berikut, mencatat detailnya ke `error.log`, lalu kembali ke menu:

```text
Maaf, terjadi kesalahan. Data yang sudah tersimpan tetap aman.
Silakan coba lagi. Kalau terus terjadi, kirim kode E20261204-095024 ke <KONTAK_PENGEMBANG>.
```

Jika error terjadi saat proses pemuatan data dan data belum berhasil dimuat, file sumber tidak boleh ditimpa oleh data kosong sebelum masalah tersebut ditangani.

Catatan di `error.log`:

```text
--- E20261204-095024 ---
Traceback (most recent call last):
  ...
TypeError: ...
```

- **Kode error** dibuat dari waktu kejadian dengan format `E` + tahun, bulan, tanggal, lalu jam, menit, detik (`E%Y%m%d-%H%M%S`). Jika beberapa error terjadi dalam detik yang sama, kode perlu diberi pembeda agar catatannya tidak tertukar.
- **`<KONTAK_PENGEMBANG>`** adalah konstanta berisi email pengembang, karena mahasiswa tidak dapat membuka `error.log` dan belum tentu mengetahui pengembangnya.
- **`error.log`** tidak ikut di-commit ke repository.
- Error yang sudah ditangani secara khusus, seperti input tidak valid, tidak perlu dicatat sebagai error tak terduga.
- `KeyboardInterrupt` ditangani secara terpisah sebagai proses keluar aplikasi dan tidak dicatat sebagai error tak terduga.

Jaring pengaman tidak menggantikan perbaikan. Error yang ditemukan saat testing tetap dicatat di `05_testing.md`, diperbaiki dengan penanganan yang spesifik, lalu diberi test case baru.

## Alur Aplikasi

**Semua jalur kembali ke menu, kecuali pilihan 0.**

- **Buka app** → **Muat nilai.json** (hilang atau rusak: data kosong) → **Tampilkan menu**.
- Dari **Tampilkan menu**, jalur bercabang ke:
  - **Pesan salah** (pilihan lain) → kembali ke menu.
  - **Keluar** (pilihan 0) → berhenti.
  - **Jalankan fitur** (pilihan 1 sampai 7) → jika ada *bug di langkah mana pun* → **Error tak terduga** (pesan dan kode untuk user, detail ke `error.log`) → kembali ke menu.

Fitur selesai, dibatalkan (Enter kosong), pesan salah, dan error tak terduga semuanya kembali ke menu.

*Alur aplikasi · loop menu dan jalur error*

Semua jalur kembali ke menu utama, kecuali ketika pengguna memilih menu 0, menekan Ctrl+C, atau menekan Ctrl+D. Di dalam setiap fitur, pola umumnya adalah memeriksa data, meminta isian, memvalidasi aturan, memproses dan menyimpan data jika diperlukan, kemudian menampilkan hasil.

## Struktur Kode (`src/ipkalc.py`)

## Struktur Kode (`src/ipkalc.py`)

| Fungsi / Variabel | Tugas | Req |
| :--- | :--- | :--- |
| `BOBOT`, `SEMESTER_MIN`, `SEMESTER_MAX`, `SKS_MIN`, `SKS_MAX`, `SKS_RENCANA_MIN`, `SKS_RENCANA_MAX`, `SKS_LULUS_DEFAULT`, `SKS_LULUS_MAX` | Konstanta batas input dan bobot nilai | R1, R4, R5, R6 |
| `FILE_DATA`, `FILE_LOG`, `FOLDER`, `KONTAK_PENGEMBANG`, `TEKS_MENU` | Konstanta lokasi file, kontak pengembang, dan teks menu | R7, NF1 |
| `keadaan`, `jumlah_kode` | Menyimpan status data rusak dan jumlah kode error dalam satu detik | R7, NF1 |
| `Batal` | Exception khusus untuk menangani pembatalan input menggunakan Enter kosong | Semua |
| `tanya`, `tanya_int`, `tanya_target`, `tanya_nilai`, `tanya_ya_tidak` | Meminta input dan melakukan validasi sesuai jenis isian | Semua |
| `tanya_atau_tetap` | Menangani input kosong pada menu ubah dengan mempertahankan nilai lama | R8 |
| `urutkan`, `rapikan_nama`, `dua_desimal`, `cari_duplikat`, `nomor_dari` | Fungsi pembantu untuk pengurutan, perapian nama, pembulatan, pengecekan duplikat, dan pencarian nomor mata kuliah | R1, R2, R3, R8, NF4 |
| `cetak_tabel`, `pilih_matkul`, `cek_data_kosong` | Menampilkan tabel, memilih mata kuliah, dan memeriksa data kosong | R2, R3, R8 |
| `menu_tambah` | Menambahkan mata kuliah | R1, R7 |
| `menu_lihat`, `cetak_tabel` | Menampilkan daftar mata kuliah | R2 |
| `menu_ubah` | Mengubah data mata kuliah setelah ringkasan perubahan dan konfirmasi | R8, R7 |
| `menu_hapus` | Menghapus mata kuliah setelah konfirmasi | R3, R7 |
| `hitung_ip` | Menghitung IPS atau IPK berdasarkan total poin dan SKS | R4, R5, R6 |
| `menu_ips` | Menampilkan IPS satu semester | R4, NF4 |
| `menu_ipk` | Menampilkan IPK kumulatif | R5, NF4 |
| `kombinasi_nilai`, `tampilkan_target`, `menu_target`, `huruf_minimal` | Menghitung dan menampilkan simulasi target IPK, kombinasi nilai, dan huruf minimal | R6, NF4 |
| `matkul_valid`, `muat_data`, `nama_cadangan`, `simpan_data`, `terapkan` | Memvalidasi, membaca, mencadangkan, dan menyimpan data mata kuliah | R7 |
| `catat_error`, `lapor_error` | Membuat kode error, mencatat traceback, dan menampilkan pesan error kepada pengguna | NF1 |
| `jalankan` | Menampilkan loop menu, menjalankan fitur, menangkap `Batal` dan error tak terduga, serta meneruskan `EOFError` untuk ditangani oleh `main` | NF1 |
| `main` | Memuat data, menangani error saat inisialisasi, serta menangani Ctrl+C dan Ctrl+D sebagai proses keluar normal | NF1, NF2 |

## Format Data (`nilai.json`)

Setiap mata kuliah memiliki `id` yang dibuat otomatis oleh aplikasi, bukan diketik oleh user. ID baru ditentukan dari ID terbesar yang sudah ada ditambah 1. Dengan demikian, ID tetap unik meskipun mata kuliah dihapus atau dipindahkan ke semester lain.

Contoh isi `nilai.json` (ID 2 sudah dihapus):

```json
[
  {
    "id": 1,
    "semester": 2,
    "nama": "Kalkulus 1",
    "sks": 3,
    "nilai": "A"
  },
  {
    "id": 3,
    "semester": 1,
    "nama": "Fisika 1",
    "sks": 3,
    "nilai": "B"
  },
  {
    "id": 4,
    "semester": 2,
    "nama": "Struktur Data",
    "sks": 4,
    "nilai": "A"
  }
]
```

Data ditampilkan kepada user berdasarkan urutan semester dari terkecil ke terbesar, kemudian ID dari terkecil ke terbesar dalam semester yang sama.

Nomor pada tabel ditampilkan secara berurutan tanpa lubang, sedangkan ID internal tidak berubah. Fitur ubah dan hapus mencari data menggunakan ID berdasarkan nomor yang dipilih user.