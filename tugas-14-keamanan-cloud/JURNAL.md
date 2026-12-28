# Jurnal Proses — Tugas 14

## Hasil Scan Gitleaks

- **Tools:** Gitleaks.
- **Metode:** Pemindaian seluruh riwayat commit repository menggunakan Gitleaks.
- **Perintah:** `gitleaks git .. --verbose --report-path ./bukti/gitleaks-report.json --report-format json`
- **Lokasi laporan:** `bukti/gitleaks-report.json`
- **Temuan:** [Isi berdasarkan hasil pemindaian Gitleaks. Tuliskan jumlah temuan dan jenis secret jika ada.]
- **Tindak lanjut:** [Jelaskan tindakan terhadap temuan. Jika terdapat kredensial asli, lakukan pencabutan atau rotasi. Jika hanya secret contoh dari Tugas 13, dokumentasikan sebagai temuan latihan.]

## Kendala Setup GitHub Secrets/Actions

1. **Kendala instalasi Gitleaks**
   - Gitleaks tidak dikenali sebagai perintah PowerShell karena executable belum tersedia pada PATH.
   - Solusi: Mengunduh dan mengekstrak Gitleaks untuk Windows, kemudian menjalankan executable menggunakan lokasi file yang benar.

2. **Kendala lokasi workflow**
   - Workflow harus ditempatkan pada direktori `.github/workflows/` di root repository.
   - Solusi: Membuat folder `.github/workflows/` pada root repository dan menempatkan file `tugas-14-ci-example.yml` di dalamnya.

3. **Kendala Git Push**
   - Push ditolak dengan pesan `fetch first` karena terdapat perubahan pada remote repository yang belum tersedia secara lokal.
   - Solusi: Melakukan sinkronisasi perubahan remote menggunakan `git pull --rebase origin main` sebelum melakukan push kembali.

4. **Pengujian GitHub Secrets/Actions**
   - Status pembuatan secret: [Isi sesuai kondisi sebenarnya.]
   - Status workflow: [Isi berhasil/gagal/belum diuji.]
   - Hasil masking secret: [Isi berdasarkan log workflow.]

## Log Penggunaan AI (Level 2)

Penggunaan AI selama pengerjaan dicatat secara transparan. Catatan berikut menggambarkan bantuan yang digunakan selama proses pengerjaan dan perlu disesuaikan dengan kebijakan penggunaan AI yang ditetapkan pada RUBRIK-UMUM.md.

| Tanggal | Tool AI | Prompt yang diberikan | Ringkasan saran/ide AI | Bagaimana diolah jadi tulisan/kode sendiri |
| ------- | ------- | --------------------- | ---------------------- | ------------------------------------------ |

| 28 Desember 2026 | ChatGPT | Bagaimana mengatasi Gitleaks yang tidak dikenali di PowerShell? | Memberikan arahan pemeriksaan lokasi executable dan cara menjalankan Gitleaks. | Menjalankan perintah secara mandiri dan menyesuaikan lokasi file pada laptop. |
| 28 Desember 2026 | ChatGPT | Bagaimana mengatur GitHub Secrets dan GitHub Actions? | Memberikan penjelasan mengenai penggunaan secret sebagai environment variable dan mekanisme masking. | Mempelajari konfigurasi dan menguji workflow pada repository kelompok. |

**Catatan kepatuhan Level 2:** Selama pengerjaan, AI juga telah digunakan untuk memberikan contoh kode workflow dan menyusun teks dokumentasi. Penggunaan tersebut melampaui batas brainstorming ide/outline yang tercantum dalam instruksi Level 2. Hal ini dicatat secara transparan untuk dikonsultasikan dan disesuaikan dengan ketentuan dosen.

## Kesimpulan Jurnal

Kegiatan Tugas 14 memberikan pemahaman mengenai pentingnya menjaga keamanan kredensial dalam pengembangan aplikasi berbasis cloud. Pemindaian Gitleaks digunakan untuk memeriksa riwayat commit repository, sedangkan GitHub Secrets dan GitHub Actions digunakan untuk mempraktikkan pengelolaan kredensial secara lebih aman.

Seluruh hasil dan kendala pengerjaan didokumentasikan sebagai bukti proses pelaksanaan tugas.
