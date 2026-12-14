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

- Semester: 1–14.
- SKS: 1–6.
- Nilai huruf: A, AB, B, BC, C, D, E (skala ITS).

Nama mata kuliah dibandingkan tanpa membedakan huruf besar/kecil dan spasi berlebih. Jadi, "kalkulus 1" dianggap sama dengan "Kalkulus 1".

Nama mata kuliah yang sama di semester berbeda tetap diperbolehkan.

Cara aplikasi menangani input yang salah dijelaskan dalam use case dan test.

## 2. Non-Functional Requirements

| ID | Non-Functional Requirement | Dicek oleh |
|:---|:---|:---|
| NF1 | App tidak pernah berhenti karena error, apa pun input user. Error yang belum diduga ditangkap, diberi kode, dan dicatat ke `error.log`. | Semua test input salah (misalnya T2–T5, T15, T18, T22, T23, T34), T43, T44 |
| NF2 | Data tidak hilang walaupun app ditutup paksa (Ctrl+C). | T40 |
| NF3 | App berjalan dengan Python 3.10 atau lebih baru tanpa install library tambahan. | T41 |
| NF4 | IPS, IPK, dan hasil target selalu ditampilkan dengan 2 angka di belakang koma. | T26, T30, T31 |

**Catatan:** Hindari NFR yang tidak bisa dicek, seperti "app mudah digunakan". Guide menyebut kalimat seperti itu terlalu samar.