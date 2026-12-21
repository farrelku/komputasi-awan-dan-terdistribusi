# Laporan Audit Twelve-Factor App — `bad_app.py`

**Kelompok:**
| No. | Nama Anggota | NIM |
| --- | ------------------------ | ------------ |
| 1 | Farrel Athallah | 103072400136 |
| 2 | Misael Arafian Fonataba | 103072400017 |
| 3 | Briliant Dahsyat Anugrah | 103072400164 |

## Factor I — Codebase

**Temuan:**

Prinsip Codebase mengharuskan aplikasi dikelola menggunakan satu repository version control yang dapat digunakan untuk beberapa deployment. Pada `bad_app.py`, tidak terdapat implementasi khusus yang menunjukkan pengelolaan codebase untuk beberapa environment. Oleh karena itu, pengelolaan repository dan proses deployment perlu diperhatikan dalam alur kerja kelompok.

**Perbaikan:**

Menggunakan satu repository GitHub sebagai tempat penyimpanan source code aplikasi. File `bad_app.py` dipertahankan sebagai bukti sebelum perbaikan, sedangkan `fixed_app.py` digunakan sebagai versi setelah perbaikan. Codebase yang sama dapat digunakan pada lingkungan development maupun production dengan konfigurasi environment variable yang berbeda.

## Factor II — Dependencies

**Temuan:**

Pada file `bad_app.py` terdapat library `requests` yang diimpor menggunakan:

```python
import requests
```

Namun, dependency tersebut tidak dicantumkan dalam file deklarasi dependency seperti `requirements.txt` dan tidak memiliki versi yang dikunci. Hal ini dapat menyebabkan aplikasi mengalami error ketika dijalankan pada lingkungan lain yang belum memiliki library tersebut atau menggunakan versi berbeda.

**Perbaikan:**

Membuat file `app/requirements.txt` untuk mendeklarasikan dependency beserta versi yang digunakan.

Isi `requirements.txt`:

```text
requests==2.32.5
```

Instalasi dependency dilakukan menggunakan perintah:

```bash
pip install -r requirements.txt
```

Dengan demikian, dependency aplikasi dapat dipasang secara eksplisit dengan versi yang telah ditentukan.

## Factor III — Config

**Temuan 1:**

Pada `bad_app.py` terdapat beberapa konfigurasi yang ditulis langsung (hardcoded) di dalam source code, yaitu:

1. `DATABASE_URL`: berisi alamat database, username, password, dan nama database.
2. `PAYMENT_API_KEY`: berisi kredensial API key payment gateway.
3. URL payment gateway: endpoint API yang ditulis langsung di dalam fungsi `kirim_notifikasi_pembayaran()`.

Penggunaan konfigurasi hardcoded menyebabkan aplikasi kurang fleksibel ketika dipindahkan ke lingkungan deployment yang berbeda serta berisiko membocorkan informasi sensitif.

**Perbaikan 1:**

Memindahkan konfigurasi tersebut agar dibaca dari environment variable menggunakan fungsi `os.getenv()`.

Contoh implementasi pada `fixed_app.py`:

```python
DATABASE_URL = os.getenv("DATABASE_URL")
PAYMENT_API_KEY = os.getenv("PAYMENT_API_KEY")
PAYMENT_API_URL = os.getenv(
    "PAYMENT_API_URL",
    "https://api.paymentgateway.example.com/v1/notify"
)
```

Konfigurasi kemudian diatur melalui environment variable sebelum aplikasi dijalankan.

**Temuan 2:**

Pada `bad_app.py` terdapat path penyimpanan log yang ditulis langsung menggunakan:

```python
LOG_PATH = "/Users/developer-a/foodgo/logs/app.log"
```

Path tersebut hanya sesuai dengan lingkungan laptop developer dan belum tentu tersedia pada server atau komputer lain.

**Perbaikan 2:**

Menggunakan environment variable `LOG_PATH` agar lokasi penyimpanan log dapat disesuaikan dengan lingkungan deployment. Jika tidak diatur, log disimpan di path relatif `logs/app.log`.

Contoh implementasi pada `fixed_app.py`:

```python
LOG_PATH = Path(os.getenv("LOG_PATH"))
```

Dengan demikian, lokasi file log tidak lagi bergantung pada path absolut laptop developer.

## Ringkasan Perubahan di `fixed_app.py`

Berikut perubahan yang dilakukan dibandingkan dengan `bad_app.py`:

1. Menambahkan import `os` untuk membaca konfigurasi dari environment variable.
2. Menambahkan import `logging` dan `pathlib.Path` untuk pengelolaan file log.
3. Mengubah konfigurasi `DATABASE_URL` menjadi environment variable.
4. Mengubah `PAYMENT_API_KEY` menjadi environment variable.
5. Memindahkan endpoint payment gateway ke environment variable `PAYMENT_API_URL`.
6. Mengubah lokasi penyimpanan log menjadi environment variable `LOG_PATH`.
7. Menambahkan validasi untuk memastikan seluruh konfigurasi wajib sudah tersedia sebelum aplikasi dijalankan.
8. Menambahkan pembuatan direktori log secara otomatis menggunakan `mkdir()`.
9. Menggunakan modul `logging` untuk mencatat aktivitas aplikasi.
10. Menambahkan timeout pada permintaan HTTP menggunakan `timeout=10`.
11. Membuat `requirements.txt` untuk mendeklarasikan dependency `requests` beserta versi yang digunakan.
12. Mempertahankan `bad_app.py` tanpa perubahan sebagai bukti kondisi aplikasi sebelum audit.

**Kesimpulan:**

Berdasarkan hasil audit dan perbaikan, aplikasi telah disesuaikan dengan tiga prinsip Twelve-Factor App yang menjadi fokus tugas, yaitu Codebase, Dependencies, dan Config. Perbaikan ini bertujuan agar aplikasi lebih mudah dikelola, dependency lebih terstruktur, konfigurasi lebih aman, serta aplikasi dapat dijalankan pada lingkungan yang berbeda tanpa bergantung pada pengaturan khusus laptop developer.
