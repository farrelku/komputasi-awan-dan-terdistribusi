# Jurnal Proses — Tugas 11

## Pemilihan Skenario Otomasi

- **Skenario dipilih:** Backup data otomatis secara terjadwal menggunakan Cron dan Rsync.
- **Alasan:** Skenario ini dipilih karena pencadangan data merupakan salah satu kebutuhan penting dalam pengelolaan server. Dengan menggunakan Cron, proses backup dapat berjalan secara otomatis sesuai jadwal tanpa harus dilakukan secara manual. Rsync digunakan untuk menyalin data dari direktori sumber ke direktori backup. Implementasi ini juga membantu memahami proses konfigurasi layanan dan otomasi pada lingkungan server Linux.

## Kendala Saat Build/Run

- **Kendala 1:** Terjadi error `exec format error` ketika container dijalankan. Hal ini disebabkan oleh masalah saat Docker mengeksekusi file script `provision.sh`, yang kemungkinan berkaitan dengan format baris atau konfigurasi entrypoint.
  - **Solusi:** Mengubah konfigurasi `ENTRYPOINT` pada Dockerfile menjadi `["/bin/bash", "/opt/provision/provision.sh"]` agar script dijalankan secara langsung menggunakan Bash.

- **Kendala 2:** Terjadi konflik nama container karena nama `foodgo-server` sudah digunakan oleh container sebelumnya.
  - **Solusi:** Menghapus container lama menggunakan perintah `docker rm -f foodgo-server`, kemudian menjalankan kembali container.

- **Kendala 3:** Memastikan layanan Cron tetap berjalan di dalam container.
  - **Solusi:** Menjalankan layanan Cron melalui perintah `service cron start` dan menggunakan `tail -f /dev/null` agar container tetap aktif.

## Bukti Otomasi Berjalan

- **Ringkasan hasil:** Proses provisioning berhasil dijalankan di dalam Docker Container berbasis Ubuntu 22.04. Direktori sumber dan backup berhasil dibuat, script backup berhasil dikonfigurasi, serta layanan Cron berhasil dijalankan. Jadwal backup diatur setiap satu menit menggunakan Cron. Proses backup pertama juga berhasil dijalankan menggunakan Rsync.

- **Pengujian:** Otomasi diuji dengan memeriksa direktori hasil backup, konfigurasi jadwal Cron, dan log aktivitas backup. Pengujian tambahan dilakukan dengan membuat file baru pada direktori sumber untuk memastikan file tersebut dapat disalin secara otomatis ke direktori backup pada jadwal berikutnya.

- **Dokumentasi:** Screenshot hasil backup, konfigurasi Cron, dan log aktivitas disimpan di dalam folder `bukti/`.

## Log Penggunaan AI (Level 2)

| Tanggal    | Tool AI | Prompt yang diberikan                                                                                            | Ringkasan saran/ide AI                                                                                | Bagaimana diolah jadi tulisan/kode sendiri                                                          |
| ---------- | ------- | ---------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------- |
| 06-12-2026 | ChatGPT | Skenario otomasi apa yang cocok untuk tugas implementasi IaaS menggunakan Docker?                                | Memberikan ide skenario backup otomatis menggunakan Cron dan Rsync.                                   | Memilih skenario backup otomatis dan menyesuaikannya dengan kebutuhan praktikum.                    |
| 06-12-2026 | ChatGPT | Apa saja tahapan yang perlu dilakukan untuk membangun sistem backup otomatis menggunakan Docker?                 | Memberikan gambaran tahapan provisioning, konfigurasi Cron, dan proses backup menggunakan Rsync.      | Menyusun tahapan implementasi sendiri dan menerapkannya pada Dockerfile serta script provisioning.  |
| 06-12-2026 | ChatGPT | Apa saja poin yang perlu dijelaskan untuk membandingkan Docker Container dan VM serta mengaitkannya dengan IaaS? | Memberikan outline pembahasan mengenai kernel, isolasi, overhead, dan pembagian tanggung jawab cloud. | Mengembangkan outline menjadi penjelasan laporan berdasarkan hasil praktikum dan pemahaman sendiri. |
