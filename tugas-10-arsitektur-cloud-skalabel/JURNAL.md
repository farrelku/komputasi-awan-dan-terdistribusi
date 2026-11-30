# JURNAL TUGAS 10 — ARSITEKTUR CLOUD YANG SKALABEL

## 1. Pengujian Kegagalan Instance

Pengujian dilakukan dengan menjalankan tiga instance aplikasi di belakang Nginx sebagai Load Balancer.

Langkah pengujian:

1. Menjalankan seluruh layanan menggunakan Docker Compose (`docker compose up -d`).
2. Memastikan kontainer `app1`, `app2`, `app3`, dan `nginx` berstatus aktif (*running*).
3. Menghentikan salah satu *instance*, yaitu `app1` (`docker compose stop app1`), saat layanan sedang berjalan.
4. Menjalankan *load test* kembali untuk mengirimkan sejumlah *request* ke alamat *load balancer*.
5. Mengamati distribusi *request* dan ketersediaan respons dari *instance* yang tersisa.

### Hasil Pengamatan

- **Instance yang dimatikan:** app1.
- **Request berhasil:** 200 request
- **Request gagal:** 0 request
- **Instance yang masih melayani request:** app2 dan app3.
- **Kesimpulan:** Ketika salah satu instance (app1) dimatikan, sistem masih dapat melayani request melalui instance app2 dan app3. Hal ini menunjukkan bahwa horizontal scaling dengan load balancer memiliki kemampuan _fault tolerance_, yaitu sistem tetap dapat berjalan meskipun salah satu instance mengalami kegagalan.

## Log Penggunaan AI (Level 2)

| **Tanggal**      | **Tool AI** | **Prompt yang diberikan**                                                                                 | **Ringkasan saran/ide AI**                                                                                                      | **Bagaimana diolah jadi tulisan/kode sendiri**                                                                                                   |
| ---------------- | ----------- | --------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------ |
| 29 November 2026 | ChatGPT     | Bagaimana menyusun perbandingan horizontal scaling dan vertical scaling pada studi kasus sistem TicketGo? | Memberikan ide aspek perbandingan, seperti jumlah instance, distribusi beban, latensi, dan ketahanan sistem.                    | Saya menggunakan ide tersebut sebagai acuan untuk menyusun tabel perbandingan berdasarkan hasil simulasi load testing yang saya lakukan sendiri. |
| 29 November 2026 | ChatGPT     | Apa saja poin yang perlu diamati ketika salah satu instance pada sistem horizontal scaling dimatikan?     | Memberikan gambaran mengenai pengamatan request berhasil, request gagal, instance yang masih aktif, dan konsep fault tolerance. | Saya menjadikan saran tersebut sebagai panduan pengamatan dan menyesuaikan kesimpulan dengan hasil pengujian yang diperoleh.                     |
