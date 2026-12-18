"""
Tugas 13 - Versi Perbaikan Twelve-Factor App (fixed_app.py)
Memenuhi prinsip:
- Factor I (Codebase): Tidak ada path lokal absolut yang bergantung pada laptop developer.
- Factor II (Dependencies): Library eksternal (requests) dideklarasikan di requirements.txt dengan versi terkunci.
- Factor III (Config): Semua kredensial & konfigurasi diambil dari environment variable.
"""

import os
import sys
import requests


def get_required_env(key):
    """Mengambil environment variable wajib; hentikan program dengan pesan jelas jika belum disetel."""
    value = os.getenv(key)
    if not value:
        print(f"[ERROR] Environment variable '{key}' belum diatur.", file=sys.stderr)
        sys.exit(1)
    return value


DATABASE_URL = get_required_env("DATABASE_URL")
PAYMENT_API_KEY = get_required_env("PAYMENT_API_KEY")
PAYMENT_API_URL = os.getenv(
    "PAYMENT_API_URL", "https://api.paymentgateway.example.com/v1/notify"
)


def kirim_notifikasi_pembayaran(user_id, jumlah):
    """Kirim notifikasi ke payment gateway eksternal menggunakan konfigurasi dari env var."""
    response = requests.post(
        PAYMENT_API_URL,
        headers={"Authorization": f"Bearer {PAYMENT_API_KEY}"},
        json={"user_id": user_id, "jumlah": jumlah},
    )
    return response.status_code


def catat_log(pesan):
    """Mengirim log langsung ke stdout (sesuai prinsip 12-Factor), tanpa menulis ke path lokal."""
    print(f"[LOG] {pesan}")


if __name__ == "__main__":
    # Tidak mencetak DATABASE_URL penuh agar kredensial tidak bocor ke log
    print("Menghubungkan ke database menggunakan konfigurasi environment variable...")
    catat_log("Aplikasi dimulai")