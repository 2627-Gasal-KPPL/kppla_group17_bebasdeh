# Project Plan: IPKalc

## 1. Project Overview

### 1.1 Problem and Users

Mahasiswa sering mengalami kesulitan dalam memantau perkembangan Indeks Prestasi Kumulatif (IPK) dan menentukan nilai yang perlu dicapai untuk memenuhi target akademik tertentu, seperti persyaratan beasiswa atau predikat cumlaude.

Perhitungan Indeks Prestasi Semester (IPS) dan IPK secara manual juga kurang praktis, terutama ketika mahasiswa harus mengelola data mata kuliah dari beberapa semester. Selain itu, perubahan nilai mata kuliah mengharuskan mahasiswa memperbarui pencatatan dan melakukan perhitungan ulang.

Untuk mengatasi permasalahan tersebut, direncanakan pengembangan **IPKalc**, sebuah aplikasi berbasis *Command-Line Interface* (CLI) menggunakan Python yang membantu mahasiswa mencatat dan mengelola data mata kuliah, menghitung IPS dan IPK, serta melakukan simulasi IPS minimal yang diperlukan untuk mencapai target IPK.

Target pengguna aplikasi ini adalah mahasiswa S1 Institut Teknologi Sepuluh Nopember (ITS) yang ingin memantau dan merencanakan perkembangan akademiknya secara mandiri.

### 1.2 Project Objectives

Pengembangan IPKalc memiliki beberapa tujuan:

1. Memudahkan mahasiswa dalam mencatat dan mengelola data mata kuliah beserta nilainya.
2. Menghitung IPS dan IPK secara otomatis berdasarkan data akademik.
3. Membantu mahasiswa merencanakan target IPK melalui simulasi IPS minimal.
4. Menyediakan penyimpanan data lokal agar data tidak perlu dimasukkan ulang setiap kali aplikasi dijalankan.
5. Menyediakan validasi input dan penanganan error untuk menjaga aplikasi tetap berjalan ketika menerima input yang tidak valid.

### 1.3 Technical Overview

| Aspect | Specification |
|---|---|
| Application | IPKalc |
| Application Type | Command-Line Interface (CLI) |
| Programming Language | Python 3.10 atau lebih baru |
| Dependencies | Python standard library (tanpa library tambahan) |
| Data Storage | Local JSON file |
| Interface | Terminal-based menu |
| Development Method | Agile, 2 sprint |
| Team Members | Deborah dan Gadhiza |

## 2. Development Approach

### 2.1 SDLC Method

Metode pengembangan yang digunakan adalah **Agile Development** dengan pendekatan iteratif melalui dua sprint.

Agile dipilih karena fitur-fitur IPKalc memiliki keterkaitan dan ketergantungan satu sama lain, sehingga lebih efektif dikembangkan secara bertahap. Pengelolaan dan penyimpanan data mata kuliah menjadi fondasi bagi fitur perhitungan IPS, IPK, dan simulasi target IPK. Oleh karena itu, fitur dasar perlu diselesaikan dan diuji terlebih dahulu sebelum fitur perhitungan dikembangkan.

### 2.2 Sprint Scope

Pengembangan dibagi menjadi dua sprint:

- **Sprint 1** (Basic Course Management): Berfokus pada pengelolaan data mata kuliah, meliputi tambah, lihat, hapus, serta penyimpanan dan pemuatan data.

- **Sprint 2** (Academic Calculation): Berfokus pada pengembangan fitur ubah mata kuliah, perhitungan IPS, perhitungan IPK, dan simulasi target IPK menggunakan data yang telah dikelola pada Sprint 1.

Kebutuhan dan use case untuk seluruh fitur diidentifikasi dan disusun pada awal proyek sebagai acuan pengembangan. Selanjutnya, setiap sprint mencakup tahapan design, implementation, dan testing sesuai ruang lingkup fiturnya.

Pengujian juga dilakukan selama proses implementasi agar kesalahan dapat ditemukan dan diperbaiki lebih awal. Setelah fitur dalam setiap sprint selesai dikembangkan, dilakukan pengujian integrasi untuk memastikan fitur-fitur dapat bekerja bersama dengan baik.

Dengan pendekatan ini, pengembangan dapat dilakukan secara bertahap, kesalahan dapat ditemukan lebih awal, dan integrasi antarfitur dapat dilakukan dengan lebih terstruktur.

## 3. Project Organization

### 3.1 Team Members and Responsibilities

Proyek IPKalc dikerjakan oleh dua anggota dengan pembagian tanggung jawab sebagai berikut.

| Development Activity | Deborah | Gadhiza |
|---|---|---|
| Project Planning | Menyusun informasi aplikasi, masalah, pengguna, tujuan, metode SDLC, fitur, serta pembagian tugas dan jadwal pengerjaan. | Melakukan review terhadap project plan dan memberikan masukan. |
| Requirements | Melakukan review terhadap requirements dan memberikan masukan. | Menyusun functional dan non-functional requirements. |
| Use Case | Membuat use case diagram dan deskripsi use case. | Melakukan review terhadap use case. |
| Design | Merancang menu, perilaku input, skala nilai, rumus perhitungan, dan penanganan error. | Merancang format data, struktur kode, dan alur aplikasi. |
| Sprint 1 Implementation | Mengembangkan input helpers, validasi input, dan fitur tambah mata kuliah. | Mengembangkan kerangka aplikasi, pengelolaan dan penyimpanan data, serta fitur lihat dan hapus mata kuliah. |
| Sprint 2 Implementation | Mengembangkan fungsi perhitungan dasar, fitur perhitungan IPK, dan simulasi target IPK. | Mengembangkan fitur perhitungan IPS dan ubah mata kuliah. |
| Testing | Menguji fitur yang dikembangkan sendiri selama implementasi dan mendokumentasikan hasil pengujian Sprint 1. | Menguji fitur yang dikembangkan sendiri selama implementasi dan mendokumentasikan hasil pengujian Sprint 2 serta ringkasan pengujian. |
| README | Melakukan review README. | Menyusun README. |

Kedua anggota juga bertanggung jawab melakukan review dokumentasi, berkoordinasi selama integrasi kode, serta melakukan pengujian integrasi dan pengujian ulang bersama untuk memastikan seluruh fitur aplikasi dapat bekerja dengan baik.

### 3.2 Development Schedule

Sebelum pengembangan dimulai, kedua anggota melakukan persiapan proyek pada 4–6 Desember 2026. Pengembangan proyek kemudian direncanakan berlangsung pada 7–14 Desember 2026 dengan pembagian pekerjaan per hari sebagai berikut.

| Hari | Deborah | Gadhiza | Berdua |
|---|---|---|---|
| Jumat, 4 Des | – | – | Bergabung dengan GitHub Organization yang disediakan asisten dosen dan membuat repository proyek. |
| Sabtu, 5 Des – Minggu, 6 Des | – | – | Diskusi persiapan proyek, identifikasi masalah, pemilihan ide, dan pemantapan fitur aplikasi. |
| Senin, 7 Des | Menyusun struktur folder, README awal, dan `01_plan.md`; membuat use case diagram dan deskripsi use case berdasarkan kebutuhan awal yang telah disepakati bersama. | Menyusun `.gitignore` dan draft `02_requirements.md`; melakukan review terhadap `01_plan.md`. | Memastikan akses repository dan kesiapan repository lokal untuk pengembangan. |
| Selasa, 8 Des | Menyusun design menu, perilaku input, skala nilai, rumus, dan error handling; mulai mengembangkan input helpers dan fitur tambah mata kuliah. | Melakukan review requirements dan use case; menyusun format data, struktur kode, dan alur aplikasi; membuat kerangka `ipkalc.py`, fitur lihat, hapus, serta penyimpanan dan pemuatan data. | – |
| Rabu, 9 Des | Mendokumentasikan hasil pengujian Sprint 1 di `05_testing.md`. | Mengembangkan pencatatan error dan penanganan exception pada alur utama aplikasi. | Menyelesaikan implementasi Sprint 1, melakukan pengujian fitur dan integrasi, memperbaiki bug, serta menguji kembali fitur yang diperbaiki. |
| Kamis, 10 Des | Memperbarui design Sprint 2; mengembangkan fungsi perhitungan dasar, fitur IPK, dan simulasi target IPK. | Mengembangkan fitur ubah mata kuliah dan fitur IPS setelah fungsi perhitungan dasar tersedia. | – |
| Jumat, 11 Des | – | Mendokumentasikan hasil pengujian Sprint 2 dan ringkasan pengujian di `05_testing.md`. | Menyelesaikan implementasi Sprint 2, melakukan pengujian fitur dan integrasi, memperbaiki bug, serta melakukan regression testing. |
| Sabtu, 12 Des | Melakukan review README. | Menyusun README. | – |
| Minggu, 13 Des | – | – | Menguji aplikasi pada laptop lain dengan mengikuti instruksi README dan melakukan pemeriksaan akhir terhadap seluruh deliverables. |
| Senin, 14 Des | – | – | Memastikan commit terakhir sudah masuk ke repository sebelum deadline pukul 10.00 WIB. Tidak ada pekerjaan baru. |

Target penyelesaian seluruh implementasi, pengujian, dan dokumentasi adalah 13 Desember 2026. Tanggal 14 Desember dialokasikan untuk pemeriksaan terakhir dan memastikan repository sudah siap dikumpulkan.

## 4. Project Management

### 4.1 GitHub Workflow

Git dan GitHub digunakan untuk mengelola source code serta mendukung kolaborasi antaranggota selama pengembangan IPKalc.

GitHub Organization disediakan oleh asisten dosen, sedangkan repository proyek dibuat secara mandiri oleh tim di dalam Organization tersebut pada 4 Desember 2026.

Alur kerja yang diterapkan:

1. Melakukan clone repository ke perangkat masing-masing.
2. Melakukan `git pull` sebelum memulai pekerjaan untuk mendapatkan perubahan terbaru.
3. Setelah menyelesaikan satu bagian pekerjaan, melakukan `git add`, `git commit`, dan `git push`.
4. Setiap anggota menggunakan akun GitHub masing-masing untuk melakukan commit agar kontribusi individu tercatat.
5. Jika kedua anggota mengerjakan file yang sama, koordinasi dilakukan sebelum push untuk menghindari konflik.
6. Jika testing menemukan bug, hasil kegagalan dicatat terlebih dahulu. Perbaikan dilakukan melalui commit terpisah dengan pesan yang diawali `Fix`.
7. Commit lama tidak diedit atau dihapus.

### 4.2 Testing Strategy

Pengujian dilakukan secara bertahap pada setiap sprint untuk memastikan fitur yang dikembangkan berjalan sesuai dengan kebutuhan aplikasi.

Selama implementasi, setiap anggota melakukan pengujian terhadap fitur yang dikembangkannya sendiri. Apabila ditemukan kesalahan, perbaikan dilakukan secara langsung dan fitur diuji kembali untuk memastikan masalah telah teratasi.

Setelah implementasi setiap sprint selesai, kedua anggota melakukan pengujian integrasi bersama dengan menjalankan alur penggunaan aplikasi secara menyeluruh, termasuk mencoba fitur yang dikembangkan oleh anggota lainnya.

Test case disusun berdasarkan kebutuhan dan ruang lingkup fitur yang telah disepakati, dengan mempertimbangkan berbagai skenario seperti input valid, input tidak valid, kondisi batas, perhitungan akademik, penyimpanan data, dan penanganan error.

Pengujian dibagi menjadi beberapa tahap:

- **Sprint 1 Testing:** Menguji fitur pengelolaan mata kuliah, validasi input, serta penyimpanan dan pemuatan data.
- **Sprint 2 Testing:** Menguji fitur ubah mata kuliah, perhitungan IPS, IPK, dan simulasi target IPK.
- **Regression Testing:** Menguji kembali fitur yang mengalami perbaikan untuk memastikan perubahan tidak menimbulkan kesalahan pada fitur lainnya.

Hasil pengujian dicatat dalam `docs/05_testing.md`, meliputi ID test, requirement terkait, input, expected result, actual result, dan status Pass atau Fail.

Setiap kesalahan yang ditemukan dicatat sesuai kondisi aktual, diperbaiki, dan diuji kembali hingga fitur berjalan sesuai dengan hasil yang diharapkan.

### 4.3 Risk Management

| Potential Risk | Mitigation |
|---|---|
| Kesalahan pengelolaan data mata kuliah memengaruhi hasil perhitungan. | Menyelesaikan dan menguji fitur pengelolaan serta penyimpanan data sebelum mengembangkan fitur perhitungan. |
| Kesalahan perhitungan IPS, IPK, atau target IPK. | Menguji hasil aplikasi menggunakan skenario pengujian dan perhitungan pembanding. |
| Input tidak valid menyebabkan aplikasi berhenti. | Menerapkan validasi input, exception handling, dan error logging. |
| Data hilang atau file JSON bermasalah. | Menguji proses penyimpanan dan pemuatan data serta penanganan file yang rusak. |
| Konflik ketika kedua anggota mengubah file yang sama. | Melakukan `git pull` sebelum bekerja dan berkoordinasi sebelum melakukan push. |
| Dokumentasi tidak sesuai dengan implementasi. | Melakukan review dan memperbarui dokumentasi setiap kali terdapat perubahan pada design atau kode. |
| Keterlambatan penyelesaian proyek. | Mengikuti pembagian sprint dan jadwal pengerjaan yang telah ditentukan serta menyelesaikan pekerjaan sebelum hari pengumpulan. |

### 4.4 Project Deliverables

Seluruh hasil pengerjaan direncanakan untuk disimpan dalam repository GitHub yang telah dibuat dengan struktur berikut:

```text
kppla_group17_bebasdeh/
|
|-- README.md
|-- .gitignore
|
|-- docs/
|   |-- 01_plan.md
|   |-- 02_requirements.md
|   |-- 03_use_case/
|   |   |-- use_case_diagram.png
|   |   |-- use_cases.md
|   |-- 04_design.md
|   |-- 05_testing.md
|
|-- src/
|   |-- ipkalc.py
```

Deskripsi deliverables:

| Deliverable | Description |
|---|---|
| `01_plan.md` | Project plan, metode SDLC, pembagian tugas, dan jadwal pengerjaan. |
| `02_requirements.md` | Functional dan non-functional requirements aplikasi. |
| `03_use_case/` | Use case diagram dan deskripsi use case. |
| `04_design.md` | Menu aplikasi, format data, rumus, struktur kode, alur aplikasi, dan penanganan error. |
| `05_testing.md` | Test case, hasil pengujian Sprint 1 dan Sprint 2, regression testing, serta ringkasan pengujian. |
| `src/ipkalc.py` | Source code aplikasi IPKalc. |
| `README.md` | Informasi anggota dan petunjuk menjalankan serta menggunakan aplikasi. |
| `.gitignore` | Daftar file yang tidak disertakan dalam repository. |


