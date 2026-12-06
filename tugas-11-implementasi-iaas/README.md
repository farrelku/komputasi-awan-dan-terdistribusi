# Tugas 11 (Pekan 11) — Implementasi IaaS

| No. | Nama Anggota             | NIM          |
| --- | ------------------------ | ------------ |
| 1   | Farrel Athallah          | 103072400136 |
| 2   | Misael Arafian Fonataba  | 103072400017 |
| 3   | Briliant Dahsyat Anugrah | 103072400164 |

## 1. Mengapa Skenario Ini Termasuk IaaS?

Skenario backup otomatis menggunakan Docker termasuk simulasi **Infrastructure as a Service (IaaS)** karena pengguna memiliki kendali untuk mengelola lingkungan sistem operasi dan perangkat lunak yang berjalan di dalamnya.

Pada implementasi ini, Ubuntu 22.04 digunakan sebagai lingkungan server. Pengguna kemudian memasang dan mengonfigurasi Cron, Rsync, serta script backup secara mandiri. Pengguna juga menentukan direktori sumber, lokasi penyimpanan backup, dan jadwal otomatisasi.

Pembagian tanggung jawab pada model IaaS adalah sebagai berikut:

| Komponen                               | Tanggung Jawab |
| -------------------------------------- | -------------- |
| Hardware fisik dan jaringan pusat data | Penyedia cloud |
| Virtualisasi dan infrastruktur server  | Penyedia cloud |
| Sistem operasi (OS)                    | Pengguna       |
| Runtime dan layanan pendukung          | Pengguna       |
| Aplikasi dan konfigurasi backup        | Pengguna       |
| Data yang disimpan                     | Pengguna       |

**Perbedaan dengan PaaS dan SaaS:**

- **IaaS:** Pengguna mengelola OS, runtime, aplikasi, dan konfigurasi server.
- **PaaS:** Penyedia platform mengelola OS dan runtime sehingga pengguna lebih fokus mengembangkan aplikasi.
- **SaaS:** Pengguna langsung menggunakan aplikasi yang sudah disediakan tanpa perlu mengelola server atau instalasi aplikasi.

Dengan demikian, skenario ini mencerminkan IaaS karena pengguna masih bertanggung jawab mengatur lingkungan server dan seluruh proses backup.

## 2. Perbedaan Docker Container dan VM Sungguhan

Docker Container dan Virtual Machine (VM) sama-sama dapat digunakan untuk menjalankan aplikasi secara terisolasi, tetapi keduanya memiliki cara kerja yang berbeda.

| Aspek             | Docker Container                                       | VM Sungguhan                                                       |
| ----------------- | ------------------------------------------------------ | ------------------------------------------------------------------ |
| Kernel            | Berbagi kernel dengan OS host                          | Memiliki kernel OS sendiri                                         |
| Sistem operasi    | Menggunakan kernel host dengan user space dari image   | Menjalankan OS guest sendiri                                       |
| Isolasi           | Menggunakan namespace dan cgroups                      | Diisolasi melalui hypervisor                                       |
| Overhead          | Lebih ringan                                           | Lebih besar karena menjalankan OS guest                            |
| Waktu menjalankan | Umumnya lebih cepat                                    | Umumnya lebih lama                                                 |
| Penggunaan        | Microservices, aplikasi web, pengujian, dan deployment | Server dengan OS berbeda, kernel khusus, atau kebutuhan isolasi OS |

### Kapan Container Lebih Cocok?

Container cocok ketika perusahaan ingin menjalankan aplikasi dengan cepat, menggunakan sumber daya lebih hemat, dan membutuhkan lingkungan aplikasi yang konsisten.

Contohnya adalah menjalankan layanan backup otomatis menggunakan Ubuntu, Cron, dan Rsync seperti pada praktikum ini.

### Kapan VM Lebih Cocok?

VM lebih cocok ketika perusahaan membutuhkan sistem operasi yang berbeda dari host, kernel Linux yang telah dimodifikasi, konfigurasi kernel khusus, atau isolasi pada tingkat sistem operasi.

### Keterbatasan Simulasi Docker

Simulasi Docker belum sepenuhnya merepresentasikan IaaS asli karena container berbagi kernel dengan sistem operasi host. Docker juga tidak menyediakan simulasi lengkap terhadap hypervisor, pengelolaan hardware virtual, dan konfigurasi jaringan virtual seperti pada layanan cloud.

Sebagai contoh, jika perusahaan membutuhkan kernel Linux custom atau ingin menjalankan Windows Server di atas host Linux, container biasa tidak dapat menggantikan VM sungguhan untuk kebutuhan tersebut.

## 3. Estimasi Kebutuhan dan Biaya Jika Menggunakan AWS EC2

Untuk menjalankan sistem backup otomatis seperti praktikum ini, spesifikasi server kecil sudah cukup karena prosesnya hanya menjalankan Ubuntu, Cron, Rsync, dan penyalinan file.

### Rekomendasi Spesifikasi Server

| Komponen       | Spesifikasi         |
| -------------- | ------------------- |
| Layanan        | AWS EC2             |
| Instance       | t2.micro            |
| CPU            | 1 vCPU              |
| RAM            | 1 GiB               |
| Sistem Operasi | Ubuntu Server Linux |
| Penyimpanan    | EBS SSD 20 GB       |

Spesifikasi tersebut cukup untuk menjalankan simulasi backup otomatis dengan kapasitas data yang tidak terlalu besar. Jika data yang dicadangkan semakin banyak atau proses backup semakin sering, kapasitas penyimpanan dan RAM dapat ditingkatkan.

### Estimasi Biaya EC2

Sebagai gambaran, harga On-Demand Linux untuk EC2 t2.micro sekitar **US$0,0116 per jam**.

Perhitungan dengan asumsi server berjalan 24 jam selama 30 hari atau 730 jam:

Biaya per bulan:

`730 jam × US$0,0116 = US$8,47`

Dengan asumsi kurs Rp16.000 per USD:

`US$8,47 × Rp16.000 = Rp135.520`

Jadi, estimasi biaya komputasi EC2 adalah sekitar **Rp135.500 per bulan**.

Biaya tersebut hanya untuk komputasi EC2 dan belum termasuk:

- Penyimpanan EBS.
- Alamat IPv4 publik.
- Transfer data keluar.
- Pajak.

Harga sebenarnya bergantung pada region AWS yang dipilih dan jenis layanan yang digunakan.

### Ketentuan Free Tier AWS

Terdapat perubahan ketentuan AWS pada 15 Juli 2025:

- Akun yang dibuat sebelum tanggal tersebut dapat memenuhi syarat penawaran lama berupa 750 jam per bulan untuk instance t2.micro atau t3.micro selama 12 bulan, sesuai ketentuan.
- Akun yang dibuat pada atau setelah tanggal tersebut menggunakan sistem kredit Free Tier. Untuk akun baru, t3.micro termasuk pilihan instance yang memenuhi syarat, sedangkan t2.micro tidak lagi tercantum sebagai pilihan yang memenuhi syarat.

Oleh karena itu, untuk akun AWS baru, sebaiknya mempertimbangkan instance **t3.micro** dan memeriksa ketersediaan serta kredit Free Tier sebelum membuat instance.

## Kesimpulan

Implementasi backup otomatis menggunakan Docker berhasil menggambarkan konsep dasar IaaS, yaitu pengguna mengelola sistem operasi, layanan pendukung, aplikasi, dan konfigurasi server.

Docker membuat simulasi lebih ringan dan mudah dijalankan dibandingkan VM sungguhan, tetapi memiliki keterbatasan karena berbagi kernel dengan host.

Jika diterapkan pada cloud seperti AWS EC2, sistem ini dapat dijalankan pada instance berukuran kecil seperti t2.micro atau t3.micro. Estimasi biaya komputasinya sekitar **US$8,47 atau Rp135.500 per bulan**, berdasarkan asumsi harga t2.micro di atas dan belum termasuk biaya tambahan lainnya.

## Referensi

1. [AWS - Amazon EC2 T2 Instances](https://aws.amazon.com/ec2/instance-types/t2/)
2. [AWS - Free Tier](https://aws.amazon.com/free/)
3. [AWS - Amazon EC2 On-Demand Pricing](https://aws.amazon.com/ec2/pricing/on-demand/)
4. [Docker - What is a Container?](https://www.docker.com/resources/what-container/)

## Rubrik Penilaian (Tugas 11)

| Komponen                                     | Bobot | Kriteria                                                              |
| -------------------------------------------- | ----- | --------------------------------------------------------------------- |
| `Dockerfile` valid & ter-build               | 20%   | Image berhasil dibangun dari base OS penuh                            |
| Script otomasi benar-benar berfungsi         | 35%   | Bukti nyata (log/screenshot) otomasi berjalan sesuai skenario dipilih |
| Analisis IaaS & keterbatasan simulasi Docker | 30%   | Paham perbedaan container vs VM, bukan sekadar definisi               |
| Proses & kontribusi kelompok                 | 15%   | `JURNAL.md`, commit history                                           |

## Batasan Penggunaan AI (Level 2)

Kebijakan **Level 2 (AI Assisted Idea Generation & Structuring)** berlaku — lihat [`../RUBRIK-UMUM.md`](../RUBRIK-UMUM.md). Boleh bertanya opsi skenario otomasi apa saja yang umum dipakai; **tidak boleh** meminta AI menuliskan isi `provision.sh` atau `Dockerfile` secara lengkap. Catat pemakaian AI di "Log Penggunaan AI" pada `JURNAL.md`.

- `JURNAL.md` wajib menjelaskan fungsi tiap bagian `provision.sh` yang kalian tulis, termasuk apa yang terjadi jika salah satu baris dihapus (coba sendiri dan catat hasilnya).
