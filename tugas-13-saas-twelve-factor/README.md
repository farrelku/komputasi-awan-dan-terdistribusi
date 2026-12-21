# Tugas 13 (Pekan 13) — SaaS & Twelve-Factor App

Berdasarkan hasil audit terhadap bad_app.py, ditemukan beberapa ketidaksesuaian dengan prinsip Twelve-Factor App pada Factor I (Codebase), Factor II (Dependencies), dan Factor III (Config).

1. Factor I – Codebase: Pengelolaan kode perlu menggunakan satu repository Git sebagai sumber utama agar perubahan dapat dilacak dan digunakan untuk berbagai lingkungan deployment.
2. Factor II – Dependencies: Library requests digunakan dalam aplikasi, tetapi belum dideklarasikan dalam file dependency. Perbaikannya dilakukan dengan membuat requirements.txt dan mengunci versi library.
3. Factor III – Config: Informasi database, API key, URL endpoint, dan lokasi file log masih ditulis langsung di dalam kode. Perbaikannya dilakukan dengan memindahkan konfigurasi tersebut ke environment variable.
   Setelah dilakukan perbaikan pada fixed_app.py, aplikasi berhasil dijalankan menggunakan konfigurasi environment variable. Pengujian juga menunjukkan bahwa aplikasi dapat mendeteksi konfigurasi wajib yang belum diatur, seperti DATABASE_URL. Dengan demikian, perbaikan membuat aplikasi lebih mudah dikelola, lebih aman, dan lebih sesuai dengan prinsip Twelve-Factor App.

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
