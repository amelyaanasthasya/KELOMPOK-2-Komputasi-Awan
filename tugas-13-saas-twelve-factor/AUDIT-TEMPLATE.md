# Laporan Audit Twelve-Factor App — `bad_app.py`

**Kelompok:** Kelompok 2

## Factor I — Codebase

**Temuan:** Ada masalah yang terdapat pada 'bad_app.py', lokasi penyimpanan catatan log ditulis langsung mengarah ke folder milik satu komputer tertentu (`LOG_PATH = "/Users/developer-a/foodgo/logs/app.log"`). Kalau aplikasi ini dipindahkan ke laptop lain atau ke server, program akan langsung error karena folder itu tidak ada. Selain itu, selama pengerjaan, file 'bad_app.py' dibiarkan utuh sebagai bukti kondisi awal, sedangkan hasil yang sudah diperbaiki diletakkan di file 'fixed_app.py'.

**Perbaikan:** Perbaikan yang dilakukan adalah menghapus lokasi folder pribadi dan mengubah fungsi 'catat_log(pesan)' supaya langsung menampilkan pesan catatan di terminal ('print(f"[LOG] {pesan}")'). Dengan begitu satu kode yang sama bisa langsung jalan di laptop atau server mana saja tanpa perlu diedit lagi.

## Factor II — Dependencies

**Temuan:** Kode 'bad_app.py' memakai bantuan pustaka luar bernama 'requests' untuk mengirim data ke layanan pembayaran, tapi tidak ada daftar yang mencatat pustaka itu dan tidak ada keterangan versinya. Akibatnya, waktu dijalankan di komputer baru aplikasi bisa gagal karena pustakanya belum terpasang.

**Perbaikan:** Membuat file 'requirements.txt' yang mencatat nama pustaka beserta nomor versi pastinya, lalu memasangnya di 'venv' agar tidak tercampur dengan komputer utama:
```
requests==2.32.3
```

## Factor III — Config

**Temuan 1:** Data rahasia dan alamat layanan ditulis langsung di dalam kode program:

- DATABASE_URL = "postgresql://admin:***@[db.internal.foodgo.com:5432/orders](https://db.internal.foodgo.com:5432/orders)"

- PAYMENT_API_KEY = "sk_live_4f9a... (sensor)"

- Alamat layanan pembayaran "https://api.paymentgateway.example.com/v1/notify" di dalam fungsi kirim_notifikasi_pembayaran().
Selain itu, isi DATABASE_URL yang memuat kata sandi ikut ditampilkan utuh ke layar saat program dijalankan.

**Perbaikan 1:** Memindahkan semua pengaturan dan data rahasia tersebut ke luar kode melalui pengaturan sistem (environment variable) memakai fungsi get_required_env(). Kalau data wajib seperti DATABASE_URL atau PAYMENT_API_KEY belum diisi, program akan berhenti dan memberi pesan peringatan yang jelas. Alamat layanan pembayaran juga bisa diatur lewat cara yang sama, dan tampilan layar diubah agar tidak lagi membocorkan kata sandi.

**Temuan 2:** Lokasi file catatan log ditulis langsung ke folder pribadi developer: LOG_PATH = "/Users/developer-a/foodgo/logs/app.log".

**Perbaikan 2:** Menghapus LOG_PATH dan mengubah pencatatan log agar langsung tercetak di layar terminal, sehingga program tidak lagi bergantung pada susunan folder di komputer tertentu.

## Ringkasan Perubahan di `fixed_app.py`

1. Menambahkan import os dan import sys supaya program bisa membaca pengaturan dari luar kode dan menampilkan pesan error dengan rapi.

2. Menambahkan fungsi get_required_env(key) untuk memastikan DATABASE_URL dan PAYMENT_API_KEY sudah diisi sebelum aplikasi berjalan.

3. Memindahkan alamat layanan pembayaran (PAYMENT_API_URL) ke pengaturan luar kode dengan alamat bawaan.

4. Menghapus lokasi folder pribadi (LOG_PATH) dan mengubah catat_log(pesan) agar langsung menampilkan pesan di layar.

5. Mengubah pesan awal aplikasi agar tidak mencetak alamat database beserta kata sandinya ke layar.

6. Menambahkan file app/requirements.txt berisi requests==2.32.3 supaya kebutuhan aplikasi tercatat jelas dengan versi yang terkunci.