"""
Tugas 10 - Load Test Sederhana
Mengirim request konkuren ke Load Balancer dan menghitung distribusi beban.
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
semaphore = threading.Semaphore(CONCURRENCY)


def kirim_request():
    with semaphore:
        try:
            with urllib.request.urlopen(TARGET_URL, timeout=5) as resp:
                body = resp.read().decode()
                instance_id = body.strip().split(":")[-1].strip()

                with lock:
                    hasil[instance_id] += 1

        except Exception:
            with lock:
                hasil["ERROR"] += 1


def main():
    print(f"Mengirim {TOTAL_REQUESTS} request dengan concurrency {CONCURRENCY} ...")
    start = time.time()

    threads = []
    for _ in range(TOTAL_REQUESTS):
        t = threading.Thread(target=kirim_request)
        threads.append(t)
        t.start()

    for t in threads:
        t.join()

    durasi = time.time() - start

    print(f"\nSelesai dalam {durasi:.2f} detik")
    print("Distribusi beban per instance:")

    for instance_id, jumlah in hasil.most_common():
        print(f"  {instance_id}: {jumlah} request")

    print(f"\nTotal request: {sum(hasil.values())}")
    print(f"Request berhasil: {sum(jumlah for key, jumlah in hasil.items() if key != 'ERROR')}")
    print(f"Request gagal: {hasil['ERROR']}")


if __name__ == "__main__":
    main()