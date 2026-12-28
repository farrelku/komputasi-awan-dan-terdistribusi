# Tugas 12 — Implementasi PaaS

| No. | Nama Anggota             | NIM          |
| --- | ------------------------ | ------------ |
| 1   | Farrel Athallah          | 103072400136 |
| 2   | Misael Arafian Fonataba  | 103072400017 |
| 3   | Briliant Dahsyat Anugrah | 103072400164 |

## 1. Link Aplikasi Aktif

Aplikasi FoodGo telah di-deploy menggunakan platform **PythonAnywhere** dengan framework Flask.

- **Platform:** PythonAnywhere
- **URL Aplikasi:** https://farrelathallah.pythonanywhere.com/
- **Endpoint Health Check:** https://farrelathallah.pythonanywhere.com/health

### Bukti Deployment

**Bukti 1. Tampilan Aplikasi FoodGo**

![Tampilan Aplikasi FoodGo](bukti/bukti2.jpg)

**Bukti 2. Dashboard PythonAnywhere**

![Dashboard PythonAnywhere](bukti/bukti3.jpg)

## 2. Analisis Perbandingan Tanggung Jawab PaaS dan IaaS

Pada implementasi ini, FoodGo menggunakan layanan Platform as a Service (PaaS) melalui PythonAnywhere. Berbeda dengan Infrastructure as a Service (IaaS), PaaS memungkinkan pengembang lebih berfokus pada pengembangan dan pengelolaan kode aplikasi tanpa harus mengatur infrastruktur server secara langsung.

### Tabel Perbandingan Tanggung Jawab

| Komponen             | IaaS (Tugas 11)          | PaaS (Tugas 12)                           |
| -------------------- | ------------------------ | ----------------------------------------- |
| Infrastruktur fisik  | Dikelola penyedia        | Dikelola penyedia                         |
| Sistem operasi       | Dikelola pengguna        | Dikelola penyedia                         |
| Security patch OS    | Dikelola pengguna        | Dikelola penyedia                         |
| Instalasi web server | Dikelola pengguna        | Disediakan dan dikelola platform          |
| Runtime Python       | Dikonfigurasi pengguna   | Disediakan platform                       |
| Library aplikasi     | Dikelola pengguna        | Dikelola pengguna                         |
| Kode aplikasi        | Dikelola pengguna        | Dikelola pengguna                         |
| Data aplikasi        | Dikelola pengguna        | Dikelola pengguna                         |
| Deployment aplikasi  | Konfigurasi lebih manual | Menggunakan fasilitas deployment platform |
| HTTPS                | Perlu dikonfigurasi      | Didukung oleh platform                    |

### Analisis

Berdasarkan implementasi FoodGo, penggunaan PaaS memberikan kemudahan bagi pengembang karena tidak perlu melakukan pengelolaan sistem operasi, instalasi web server, maupun pemeliharaan infrastruktur server secara langsung. PythonAnywhere menyediakan lingkungan untuk menjalankan aplikasi Python sehingga pengembang dapat lebih berfokus pada kode aplikasi dan fungsionalitas sistem.

Pada implementasi IaaS di Tugas 11, pengembang memiliki tanggung jawab lebih besar terhadap pengelolaan sistem operasi, instalasi perangkat lunak server, konfigurasi lingkungan aplikasi, serta pemeliharaan keamanan server.

Dengan demikian, PaaS mengurangi beban pengelolaan infrastruktur, sedangkan IaaS memberikan kontrol yang lebih besar terhadap konfigurasi server. Hal ini berkaitan dengan konsep _Shared Responsibility_, yaitu pembagian tanggung jawab antara penyedia layanan cloud dan pengguna layanan.

## 3. Penanganan Kebutuhan Library Sistem Operasi Khusus

Dalam penggunaan PaaS, terdapat keterbatasan dalam mengakses dan mengubah konfigurasi sistem operasi. Apabila aplikasi membutuhkan library sistem operasi khusus, seperti driver perangkat keras atau dependensi sistem tertentu yang tidak didukung oleh platform, proses instalasi dan deployment dapat mengalami kendala.

Dalam kondisi tersebut, penggunaan IaaS atau kontainer dengan konfigurasi khusus lebih tepat karena pengembang memiliki kontrol lebih besar terhadap sistem operasi, instalasi dependensi, serta konfigurasi lingkungan aplikasi.

Oleh karena itu, pemilihan antara PaaS dan IaaS perlu disesuaikan dengan kebutuhan aplikasi dan tingkat kontrol infrastruktur yang diperlukan.
