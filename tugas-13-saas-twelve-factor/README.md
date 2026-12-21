# Tugas 13 (Pekan 13) — SaaS & Twelve-Factor App

Berdasarkan hasil audit terhadap bad_app.py, ditemukan beberapa ketidaksesuaian dengan prinsip Twelve-Factor App pada Factor I (Codebase), Factor II (Dependencies), dan Factor III (Config).

1. Factor I – Codebase: pengelolaan kode pada aplikasi perlu menggunakan satu repository Git sebagai sumber utama. Repository tersebut berfungsi untuk menyimpan, melacak, dan mengelola perubahan kode. Dengan demikian, aplikasi dapat dikembangkan dan digunakan pada berbagai lingkungan deployment dengan basis kode yang konsisten.
2. Factor II – Dependencies: Aplikasi menggunakan library requests, tetapi library tersebut belum dideklarasikan secara eksplisit. Perbaikan dilakukan dengan membuat file requirements.txt yang mencantumkan library beserta versi yang digunakan. Langkah ini membantu memastikan bahwa seluruh dependency dapat diinstal secara konsisten pada lingkungan pengembangan maupun deployment.
3. Factor III – Setelah perbaikan diterapkan pada file fixed_app.py, aplikasi berhasil dijalankan menggunakan konfigurasi melalui environment variable. Pengujian juga dilakukan dengan memeriksa kondisi ketika konfigurasi wajib, seperti DATABASE_URL, belum tersedia. Aplikasi dapat mendeteksi konfigurasi yang belum diatur dan memberikan penanganan yang sesuai.

## Ringkasan Hasil Audit

Berdasarkan hasil audit, ditemukan permasalahan pada
Factor I, Factor II, dan Factor III. Perbaikan telah
dilakukan dan diuji.

### Bukti Hasil Audit

**1. Factor I – Codebase**

![Bukti Codebase](bukti/codebase.jpg)

**2. Factor II – Dependencies**

![Bukti Requirements](bukti/depedensi.jpg)

**3. Factor III – Config Berhasil**

![Bukti Config Berhasil](bukti/Bukti-validasi-Factor-III.jpg)

**4. Pengujian Validasi Config**

![Bukti Validasi Config](bukti/Config-berhasil.jpg)
