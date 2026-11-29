# Tugas 10 — Arsitektur Cloud yang Skalabel

| No. | Nama Anggota             | NIM          |
| --- | ------------------------ | ------------ |
| 1   | Farrel Athallah          | 103072400136 |
| 2   | Misael Arafian Fonataba  | 103072400017 |
| 3   | Briliant Dahsyat Anugrah | 103072400164 |

## 1. Bukti Distribusi Beban (Horizontal Scaling)

Pengujian dilakukan menggunakan Nginx sebagai Load Balancer yang mendistribusikan request ke tiga instance aplikasi, yaitu app1, app2, dan app3.

Pengujian menggunakan konfigurasi:

- Total request: 300
- Concurrency: 30
- Target: `http://localhost:8080/`

Hasil pengujian:

| Instance       | Jumlah Request |
| -------------- | -------------: |
| app1           |            100 |
| app2           |            100 |
| app3           |            100 |
| Total berhasil |            300 |
| Request gagal  |              0 |

Berdasarkan hasil tersebut, request berhasil didistribusikan ke beberapa instance aplikasi. Hal ini menunjukkan bahwa Nginx bekerja sebagai Load Balancer dan tidak hanya meneruskan seluruh request ke satu server.

## 2. Perbandingan Horizontal Scaling dan Vertical Scaling

### Horizontal Scaling

Horizontal Scaling dilakukan dengan menambah jumlah instance aplikasi dari tiga menjadi empat instance, yaitu app1, app2, app3, dan app4.

Dengan bertambahnya instance, beban request dapat dibagi ke lebih banyak server. Pendekatan ini membantu mengurangi beban yang harus ditangani oleh setiap instance.

### Vertical Scaling

Vertical Scaling dilakukan dengan meningkatkan kapasitas resource pada satu instance aplikasi, misalnya dengan memberikan alokasi CPU dan memori yang lebih besar.

Pendekatan ini meningkatkan kemampuan satu server dalam memproses request, tetapi seluruh beban tetap bergantung pada satu instance tersebut.

### Hasil Perbandingan

| Aspek                              | Horizontal Scaling                                           | Vertical Scaling                               |
| ---------------------------------- | ------------------------------------------------------------ | ---------------------------------------------- |
| Jumlah instance                    | 3–4 instance                                                 | 1 instance                                     |
| Penambahan kapasitas               | Menambah server                                              | Meningkatkan resource server                   |
| Distribusi beban                   | Dibagi ke beberapa instance                                  | Ditangani satu instance                        |
| Ketahanan jika satu instance gagal | Masih dapat dilayani instance lain jika LB dan backend sehat | Dapat terganggu karena hanya ada satu instance |
| Hasil latensi                      | Total waktu 0,95 detik                                       | Total waktu 0,95 detik                         |
| Jumlah request gagal               | 0 request                                                    | 0 request                                      |

Berdasarkan hasil eksperimen, pendekatan [isi berdasarkan hasil] memberikan performa yang lebih baik pada pengujian ini.

Untuk menghadapi fenomena thundering herd seperti pada TicketGo, Horizontal Scaling lebih sesuai karena beban dapat dibagi ke beberapa instance aplikasi. Selain itu, kegagalan satu instance tidak harus menyebabkan seluruh layanan berhenti selama masih tersedia instance lain yang sehat dan Load Balancer dapat menghindari backend yang gagal.

## 3. Keterbatasan Simulasi dibandingkan Auto-Scaling Cloud

Simulasi ini masih menggunakan proses penambahan instance secara manual melalui Docker Compose. Ketika kebutuhan kapasitas meningkat, pengguna harus mengubah konfigurasi, menambahkan instance, kemudian menjalankan ulang layanan.

Pada layanan cloud sungguhan, seperti AWS Auto Scaling Group, jumlah instance dapat bertambah atau berkurang secara otomatis berdasarkan metrik tertentu, misalnya penggunaan CPU, jumlah request, atau kondisi kesehatan instance.

Agar simulasi ini dapat dikembangkan menjadi sistem auto-scaling, diperlukan beberapa komponen:

1. **Metric Collector**: Mengumpulkan metrik penggunaan CPU, memori, dan jumlah request.
2. **Auto-Scaler**: Menganalisis metrik dan menentukan kapan instance perlu ditambah atau dikurangi.
3. **Health Check**: Memeriksa apakah setiap instance aplikasi masih berjalan dan dapat menerima request.
4. **Load Balancer Integration**: Memastikan instance yang baru ditambahkan dapat menerima request dan instance yang tidak sehat tidak lagi digunakan.

Dengan komponen tersebut, proses penambahan dan pengurangan instance dapat berjalan otomatis tanpa harus dilakukan secara manual oleh administrator.
