# Tugas 14 (Pekan 14) — Keamanan Cloud

| No. | Nama Anggota             | NIM          |
| --- | ------------------------ | ------------ |
| 1   | Farrel Athallah          | 103072400136 |
| 2   | Misael Arafian Fonataba  | 103072400017 |
| 3   | Briliant Dahsyat Anugrah | 103072400164 |

# JURNAL TUGAS 14 – KEAMANAN CLOUD

## 2. Tujuan

Kegiatan ini bertujuan untuk memahami pentingnya keamanan kredensial dalam lingkungan cloud, khususnya dalam mencegah kebocoran access key atau API key akibat kesalahan pengelolaan repositori Git.

Tujuan khusus kegiatan ini adalah:

1. Melakukan pemindaian repositori menggunakan Gitleaks untuk mendeteksi kredensial yang pernah ter-commit dalam riwayat Git.
2. Mempraktikkan penggunaan GitHub Secrets untuk menyimpan informasi rahasia secara aman.
3. Mengimplementasikan GitHub Actions untuk menggunakan secret sebagai environment variable tanpa menampilkan nilai aslinya pada log.
4. Memahami Shared Responsibility Model antara penyedia layanan cloud dan pengguna.
5. Memahami penerapan prinsip Least Privilege dalam pengelolaan hak akses IAM.

## 3. Alat dan Bahan

1. Laptop dengan sistem operasi Windows.
2. Git dan GitHub.
3. Gitleaks sebagai alat pemindaian keamanan repositori.
4. Visual Studio Code untuk mengedit file konfigurasi.
5. GitHub Actions untuk menjalankan workflow otomatis.
6. Repository hasil fork tugas Komputasi Awan dan Terdistribusi.

## 4. Langkah-Langkah Pengerjaan

### 4.1 Pemindaian Repositori Menggunakan Gitleaks

Pada tahap pertama dilakukan instalasi Gitleaks pada sistem operasi Windows dengan mengunduh binary dari halaman GitHub Releases.

Setelah berhasil diunduh dan diekstrak, Gitleaks dijalankan melalui PowerShell untuk melakukan pemindaian terhadap seluruh riwayat commit repository.

Perintah yang digunakan:

```powershell
.\gitleaks.exe git .. --verbose --report-path .\bukti\gitleaks-report.json --report-format json
```

Pemindaian bertujuan untuk menemukan kemungkinan kredensial atau informasi sensitif yang pernah dimasukkan ke dalam repository, termasuk file pada commit sebelumnya.

Hasil pemindaian disimpan dalam format JSON pada lokasi:

`bukti/gitleaks-report.json`

**Bukti pemindaian Gitleaks:**

- Laporan hasil scan: [`bukti/gitleaks-report.json`](bukti/gitleaks-report.json)

### 4.2 Konfigurasi GitHub Secrets

Tahap kedua dilakukan dengan membuat secret pada repository GitHub melalui menu:

`Settings → Secrets and variables → Actions`

Secret dibuat dengan konfigurasi berikut:

| Parameter          | Nilai                     |
| ------------------ | ------------------------- |
| Secret Name        | `DUMMY_API_KEY`           |
| Secret Value       | Nilai contoh (dummy)      |
| Lokasi Penyimpanan | GitHub Repository Secrets |

Secret tersebut digunakan sebagai simulasi kredensial API. Nilainya tidak disimpan secara langsung di dalam kode sumber repository.

### 4.3 Konfigurasi GitHub Actions

Selanjutnya dilakukan konfigurasi workflow GitHub Actions melalui file:

`.github/workflows/tugas-14-ci-example.yml`

Workflow dikonfigurasi agar berjalan ketika terdapat perubahan pada folder `tugas-14-keamanan-cloud/` dan dapat dijalankan secara manual menggunakan `workflow_dispatch`.

Secret `DUMMY_API_KEY` diakses melalui environment variable menggunakan sintaks:

```yaml
env:
  DUMMY_API_KEY: ${{ secrets.DUMMY_API_KEY }}
```

Workflow melakukan pemeriksaan ketersediaan secret dan demonstrasi mekanisme masking untuk memastikan nilai secret tidak ditampilkan dalam bentuk teks biasa pada log.

### 4.4 Pengujian Workflow

Setelah konfigurasi selesai, perubahan repository dikirim ke GitHub menggunakan Git.

Workflow kemudian dijalankan melalui menu Actions pada repository GitHub.

Pengujian dilakukan untuk memastikan:

1. Workflow dapat berjalan tanpa kesalahan.
2. GitHub Actions berhasil membaca secret yang telah dibuat.
3. Nilai secret tidak ditampilkan secara langsung pada log.
4. GitHub melakukan masking terhadap nilai secret.

**Bukti keberhasilan workflow:**

![GitHub Actions Success](bukti/github-actions-success.png)

Lokasi file: `bukti/github-actions-success.png`

**Bukti masking secret pada log:**

![GitHub Actions Masking](bukti/github-actions-masking.png)

Lokasi file: `bukti/github-actions-masking.png`

## 5. Hasil Pengerjaan

| No. | Aktivitas                            | Hasil                                       |
| --- | ------------------------------------ | ------------------------------------------- |
| 1   | Instalasi Gitleaks                   | Berhasil diinstal                           |
| 2   | Pemindaian repository                | Sesuai hasil laporan Gitleaks               |
| 3   | Penyimpanan laporan Gitleaks         | `bukti/gitleaks-report.json`                |
| 4   | Pembuatan GitHub Secrets             | `DUMMY_API_KEY`                             |
| 5   | Konfigurasi GitHub Actions           | `.github/workflows/tugas-14-ci-example.yml` |
| 6   | Pengujian ketersediaan secret        | Sesuai hasil workflow                       |
| 7   | Pengujian masking secret             | Sesuai hasil log workflow                   |
| 8   | Analisis Shared Responsibility Model | Dibahas dalam README.md                     |
| 9   | Analisis Least Privilege             | Dibahas dalam README.md                     |

## 6. Analisis dan Pembahasan

Berdasarkan kegiatan yang dilakukan, keamanan kredensial merupakan aspek penting dalam pengembangan aplikasi berbasis cloud. Kredensial yang tidak dikelola dengan baik dapat menyebabkan pihak yang tidak berwenang memperoleh akses terhadap sumber daya cloud.

Penggunaan Gitleaks membantu mendeteksi kemungkinan kebocoran kredensial yang terdapat dalam riwayat commit repository. Sementara itu, GitHub Secrets memberikan mekanisme penyimpanan informasi rahasia agar tidak perlu dituliskan secara langsung di dalam kode sumber.

Penggunaan GitHub Actions juga menunjukkan bagaimana secret dapat digunakan oleh workflow melalui environment variable tanpa harus menampilkan nilai aslinya pada log.

Selain itu, penggunaan `.gitignore` membantu mencegah file konfigurasi sensitif seperti `.env` ikut ter-commit. Prinsip Least Privilege juga diperlukan untuk membatasi hak akses kredensial sesuai kebutuhan aplikasi.

## 7. Kesimpulan

Melalui kegiatan ini, dapat dipahami bahwa keamanan cloud tidak hanya menjadi tanggung jawab penyedia layanan cloud, tetapi juga pengguna atau developer.

Pemindaian repository menggunakan Gitleaks membantu mengidentifikasi kemungkinan kredensial yang pernah ter-commit. Penggunaan GitHub Secrets dan GitHub Actions memberikan pemahaman mengenai pengelolaan informasi rahasia dalam proses otomatisasi pengembangan aplikasi.

Selain itu, penggunaan `.gitignore` dan penerapan prinsip Least Privilege merupakan langkah penting untuk mengurangi risiko kebocoran serta penyalahgunaan kredensial.

Dengan demikian, pengelolaan kredensial yang aman perlu diterapkan sejak tahap pengembangan hingga aplikasi dijalankan di lingkungan cloud.
