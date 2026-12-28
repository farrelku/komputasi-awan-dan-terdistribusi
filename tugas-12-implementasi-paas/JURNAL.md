# Jurnal Proses — Tugas 12

## Platform PaaS dipilih

- **Nama platform:** PythonAnywhere.
- **Alasan:** PythonAnywhere dipilih karena menyediakan layanan hosting Python dengan paket Beginner (Free), tidak memerlukan kartu kredit untuk pendaftaran paket gratis, mendukung framework Flask, serta menyediakan konfigurasi server dan web server tanpa harus mengelola sistem operasi secara langsung.

## Kendala saat deploy

1. **Aplikasi masih menampilkan Hello from Flask!**
   - Penyebab: Aplikasi yang dijalankan masih menggunakan konfigurasi Flask bawaan PythonAnywhere.
   - Solusi: Mengubah konfigurasi WSGI agar mengarah ke aplikasi FoodGo melalui file `app.py`.

2. **Error ModuleNotFoundError: No module named 'app'**
   - Penyebab: PythonAnywhere tidak dapat menemukan modul `app` ketika menjalankan konfigurasi WSGI.
   - Solusi: Memeriksa lokasi file menggunakan perintah `ls -la` pada direktori `~/mysite` dan memeriksa kembali konfigurasi path pada file WSGI.

3. **Error Unhandled Exception**
   - Penyebab: Terjadi kegagalan saat PythonAnywhere memuat aplikasi Flask.
   - Solusi: Memeriksa error log PythonAnywhere untuk mengetahui penyebab kesalahan dan melakukan perbaikan konfigurasi WSGI.

## Link aplikasi aktif

- URL aplikasi: https://farrelatallah.pythonanywhere.com/
- Endpoint health check: https://farrelatallah.pythonanywhere.com/health
- Status deployment: Dalam proses perbaikan dan pengujian ulang.

## Log Penggunaan AI (Level 2)

| Tanggal    | Tool AI | Prompt yang diberikan                                                                          | Ringkasan saran/ide AI                                                                                                  | Bagaimana diolah jadi tulisan/kode sendiri                                                                                                    |
| ---------- | ------- | ---------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------- |
| 28-12-2026 | ChatGPT | Bagaimana cara mengerjakan Tugas 12 Implementasi PaaS?                                         | Memberikan gambaran tahapan implementasi PaaS, mulai dari persiapan aplikasi Flask, pengujian lokal, hingga deployment. | Digunakan sebagai referensi untuk memahami urutan pengerjaan tugas dan menyusun rencana implementasi kelompok.                                |
| 28-12-2026 | ChatGPT | Bagaimana cara mengatasi error ModuleNotFoundError: No module named 'app' pada PythonAnywhere? | Menyarankan pemeriksaan struktur direktori, lokasi file `app.py`, dan konfigurasi WSGI.                                 | Kelompok melakukan pemeriksaan direktori menggunakan terminal PythonAnywhere dan mengevaluasi konfigurasi WSGI berdasarkan hasil pemeriksaan. |
