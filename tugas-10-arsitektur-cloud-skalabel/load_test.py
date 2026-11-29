
"""
Tugas 10 - Load Test Sederhana

Mengirim banyak request konkuren ke Load Balancer
dan menghitung distribusi request setiap instance.
"""

import urllib.request
import threading
import time
from collections import Counter

TARGET_URL = "http://localhost:8080/"
TOTAL_REQUESTS = 300
CONCURRENCY = 30

hasil = Counter()
lock = threading.Lock()

# Membatasi maksimal 30 request berjalan bersamaan
semaphore = threading.Semaphore(CONCURRENCY)


def kirim_request():

    # TODO 1: Lakukan GET request
    try:
        with semaphore:
            with urllib.request.urlopen(TARGET_URL, timeout=10) as resp:

                body = resp.read().decode("utf-8")

                # TODO 2: Ekstrak ID instance dari response
                # Format: Ditangani oleh instance: app1
                instance_id = body.split(":")[-1].strip()

                # Update Counter secara thread-safe
                with lock:
                    hasil[instance_id] += 1

    except Exception as e:
        with lock:
            hasil["ERROR"] += 1


def main():

    print("=" * 45)
    print("       TICKETGO LOAD BALANCING TEST")
    print("=" * 45)

    print(f"Target URL    : {TARGET_URL}")
    print(f"Total Request : {TOTAL_REQUESTS}")
    print(f"Concurrency   : {CONCURRENCY}")

    start = time.time()

    threads = []

    for _ in range(TOTAL_REQUESTS):

        t = threading.Thread(target=kirim_request)

        threads.append(t)
        t.start()

    # Menunggu semua thread selesai
    for t in threads:
        t.join()

    durasi = time.time() - start

    print("\n========== HASIL LOAD TEST ==========")

    print(f"Total Request : {TOTAL_REQUESTS}")
    print(f"Total Waktu   : {durasi:.2f} detik")

    print("\nDistribusi Beban per Instance:")

    for instance_id, jumlah in hasil.most_common():

        persentase = jumlah / TOTAL_REQUESTS * 100

        print(
            f"{instance_id}: {jumlah} request "
            f"({persentase:.2f}%)"
        )

    total_berhasil = sum(
        jumlah for instance_id, jumlah in hasil.items()
        if instance_id != "ERROR"
    )

    print("\n========== RINGKASAN ==========")
    print(f"Berhasil : {total_berhasil}")
    print(f"Gagal    : {hasil['ERROR']}")

    print("=" * 45)


if __name__ == "__main__":
    main()
