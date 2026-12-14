# Requirements

Dokumen ini berisi delapan *functional requirements* (apa yang dilakukan aplikasi) dan empat *non-functional requirements* (seberapa baik aplikasi bekerja). Seluruh requirement dapat diverifikasi melalui pengujian.

## 1. Functional Requirements

| ID | Requirement | Sprint |
|:---|:---|:---:|
| R1 | User bisa menambah mata kuliah dengan semester, nama, SKS, dan nilai huruf. Nama tidak boleh sama dengan mata kuliah lain di semester yang sama. | 1 |
| R2 | User bisa melihat daftar mata kuliah, semua atau per semester. | 1 |
| R3 | User bisa menghapus mata kuliah berdasarkan nomornya. | 1 |
| R4 | User bisa melihat IPS untuk satu semester. | 2 |
| R5 | User bisa melihat IPK dari semua semester. | 2 |
| R6 | User bisa melihat IPS minimal yang dibutuhkan untuk mencapai target IPK serta kombinasi nilai yang memungkinkan. | 2 |
| R7 | Data disimpan ke `nilai.json` dan dimuat lagi saat aplikasi dibuka. | 1 |
| R8 | User bisa mengubah semester, nama, SKS, atau nilai mata kuliah berdasarkan nomornya. | 2 |

### 1.1 Constraints

Batasan yang berlaku:

- Semester mata kuliah: bilangan bulat 1–14.
- SKS setiap mata kuliah: bilangan bulat 1–6.
- Nilai huruf: A, AB, B, BC, C, D, E (skala ITS). Huruf kecil diterima dan disimpan sebagai huruf besar.
- Target IPK simulasi: angka 0–4. Koma diterima sebagai pemisah desimal.
- SKS semester depan untuk simulasi: bilangan bulat 1–24.
- Total SKS kelulusan untuk simulasi: bilangan bulat 1–200 dan harus lebih besar daripada total SKS yang sudah ditempuh. Jika Enter kosong, aplikasi menggunakan nilai default 144 SKS.

Nama mata kuliah dibandingkan tanpa membedakan huruf besar/kecil dan spasi berlebih. Spasi di awal dan akhir dihapus, sedangkan beberapa spasi berurutan di tengah dirapikan menjadi satu spasi. Contohnya, "  kalkulus   1 " dianggap sama dengan "Kalkulus 1".

Nama mata kuliah yang sama di semester berbeda tetap diperbolehkan.

Cara aplikasi menangani input yang salah dijelaskan dalam use case dan test.
## 2. Non-Functional Requirements


| ID | Non-Functional Requirement | Dicek oleh |
|:---|:---|:---|
| NF1 | Aplikasi tetap berjalan ketika terjadi kesalahan input maupun error tak terduga. Kesalahan input ditangani dengan pesan validasi, sedangkan error tak terduga ditangkap, diberi kode, dicatat ke `error.log`, dan aplikasi kembali ke menu utama. | Semua test input salah (misalnya T2–T5, T15, T18, T22, T23, T34), T42, T44 |
| NF2 | Data yang berhasil ditambahkan, diubah, atau dihapus disimpan ke `nilai.json` sebelum aplikasi menampilkan pesan keberhasilan, sehingga data tetap tersedia setelah aplikasi dihentikan dengan Ctrl+C dan dijalankan kembali. | T40 |
| NF3 | Aplikasi dapat dijalankan menggunakan Python versi 3.10 atau lebih baru tanpa menginstal library pihak ketiga. | T41 |
| NF4 | Nilai IPS, IPK, dan IPS minimum yang ditampilkan pada hasil simulasi target menggunakan dua angka di belakang koma. | T26, T30, T31 (Run 2) |