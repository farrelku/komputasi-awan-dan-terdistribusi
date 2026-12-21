
"""
Tugas 13 - Aplikasi Setelah Audit Twelve-Factor App

Factor I   : Codebase dikelola dalam satu repository Git.
Factor II  : Dependency dideklarasikan di requirements.txt.
Factor III : Konfigurasi menggunakan environment variable.
"""

import os
import logging
from pathlib import Path

import requests


# ==========================================
# FACTOR III - CONFIG
# ==========================================

DATABASE_URL = os.getenv("DATABASE_URL")
PAYMENT_API_KEY = os.getenv("PAYMENT_API_KEY")

PAYMENT_API_URL = os.getenv(
    "PAYMENT_API_URL",
    "https://api.paymentgateway.example.com/v1/notify"
)

LOG_PATH = Path(
    os.getenv("LOG_PATH", "logs/app.log")
)


# Validasi konfigurasi wajib
if not DATABASE_URL:
    raise RuntimeError("DATABASE_URL belum diatur!")

if not PAYMENT_API_KEY:
    raise RuntimeError("PAYMENT_API_KEY belum diatur!")


# ==========================================
# LOGGING
# ==========================================

LOG_PATH.parent.mkdir(parents=True, exist_ok=True)

logging.basicConfig(
    filename=str(LOG_PATH),
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


# ==========================================
# FUNGSI NOTIFIKASI PEMBAYARAN
# ==========================================

def kirim_notifikasi_pembayaran(user_id, jumlah):

    response = requests.post(
        PAYMENT_API_URL,
        headers={
            "Authorization": f"Bearer {PAYMENT_API_KEY}"
        },
        json={
            "user_id": user_id,
            "jumlah": jumlah
        },
        timeout=10
    )

    return response.status_code


# ==========================================
# FUNGSI LOG
# ==========================================

def catat_log(pesan):
    logging.info(pesan)


# ==========================================
# MAIN PROGRAM
# ==========================================

if __name__ == "__main__":

    # Jangan mencetak kredensial database
    print("Konfigurasi database berhasil dibaca.")

    catat_log("Aplikasi dimulai")

    print("Aplikasi berhasil dijalankan.")
