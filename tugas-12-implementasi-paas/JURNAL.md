# Jurnal Proses — Tugas 12

## Platform PaaS dipilih
- Nama platform: PythonAnywhere.
- Alasan: PythonAnywhere dipilih karena menyediakan layanan hosting aplikasi Python dan Flask dengan tingkat gratis (Free Beginner), tanpa perlu memasukkan kartu kredit untuk menggunakan layanan gratisnya. Platform ini memudahkan deployment aplikasi tanpa harus mengelola sistem operasi server secara manual.

## Kendala saat deploy
- Error build/start yang ditemui dan cara mengatasinya: Library Flask belum ditemukan. Ketika aplikasi dijalankan, muncul pesan ModuleNotFoundError: No module named 'flask'. Kendala diatasi dengan menginstal Flask dan Gunicorn menggunakan pip.
- Render meminta verifikasi kartu pembayaran. Meskipun memilih paket Free, muncul permintaan untuk menambahkan kartu. Kendala diatasi dengan beralih menggunakan PythonAnywhere.
- Konfigurasi WSGI belum sesuai. Aplikasi membutuhkan pengaturan WSGI agar dapat dijalankan di PythonAnywhere. Kendala diatasi dengan menambahkan direktori aplikasi dan menghubungkan objek Flask melalui file WSGI.

## Link aplikasi aktif
- URL: https://amelyaanasthasya.pythonanywhere.com/
- Status: Berhasil di-deploy dan dapat diakses melalui browser. (Masa berlaku link hanya sampai 18 Janurai 2027)
- Hasil pengujian: Halaman FoodGo berhasil ditampilkan dengan informasi nama kelompok, waktu server, dan pesan "Aplikasi berhasil dijalankan!".

## Log Penggunaan AI (Level 2)

> Wajib diisi sesuai kebijakan Level 2 di [`../RUBRIK-UMUM.md`](../RUBRIK-UMUM.md). Tulis "Tidak memakai AI" pada baris pertama jika memang tidak dipakai. Hanya untuk brainstorming ide/outline — bukan untuk kode/analisis/teks akhir.

| Tanggal | Tool AI | Prompt yang diberikan | Ringkasan saran/ide AI | Bagaimana diolah jadi tulisan/kode sendiri |
|---|---|---|---|---|
| 18 Desember 2026 | Chat GPT | Jelaskan step by step pengerjaan | Pengerjaan Tugas 12 dimulai dengan menyiapkan aplikasi FoodGo menggunakan Flask dan melengkapi kode aplikasi. Setelah itu, aplikasi diuji secara lokal untuk memastikan dapat berjalan dengan baik. Selanjutnya, source code diunggah ke repository GitHub Kelompok 2. Proses deployment kemudian dicoba menggunakan Render, tetapi mengalami kendala karena muncul permintaan kartu pembayaran. Oleh karena itu, kelompok beralih menggunakan PythonAnywhere dengan membuat Web App, menginstal library yang dibutuhkan, mengatur konfigurasi WSGI, dan melakukan pengujian melalui URL publik. | Berdasarkan proses pengerjaan, aplikasi FoodGo berhasil di-deploy menggunakan PythonAnywhere dan dapat diakses secara online melalui browser |
| 18 Desember 2026 | Chat GPT | Tutorial menggunakan render | Deployment menggunakan Render dilakukan dengan membuat akun dan menghubungkan repository GitHub Kelompok 2. Selanjutnya, dilakukan pengaturan nama aplikasi, bahasa Python, branch, Root Directory, Build Command, Start Command, serta memilih paket Free. Setelah konfigurasi selesai, proses deployment dimulai dengan menekan tombol Deploy Web Service. Namun, Render meminta penambahan kartu pembayaran meskipun paket Free telah dipilih sehingga proses deployment tidak dilanjutkan. | Render menyediakan kemudahan deployment melalui integrasi GitHub. Namun, karena muncul permintaan verifikasi kartu pembayaran, kelompok memilih PythonAnywhere sebagai alternatif platform PaaS. |
| 18 Desember 2026 | Chat GPT | Tutorial menggunakan pythonAnywhere | Deployment menggunakan PythonAnywhere dimulai dengan membuat akun gratis dan memilih menu Web untuk membuat Web App baru. Konfigurasi dilakukan menggunakan Manual Configuration dengan versi Python yang tersedia. Selanjutnya, repository GitHub dihubungkan melalui Bash Console menggunakan perintah git clone. Setelah masuk ke direktori aplikasi, library yang dibutuhkan diinstal menggunakan perintah pip install --user -r requirements.txt. Kemudian, dilakukan pengaturan file WSGI dengan menambahkan lokasi direktori aplikasi dan menghubungkan objek Flask. Setelah konfigurasi disimpan, aplikasi di-reload dan diuji melalui URL publik PythonAnywhere. | Proses deployment menggunakan PythonAnywhere berhasil dilakukan. Aplikasi FoodGo dapat diakses melalui alamat https://amelyaanasthasya.pythonanywhere.com/. Hal ini menunjukkan bahwa layanan PaaS memudahkan pengembang menjalankan aplikasi secara online tanpa harus mengelola infrastruktur server secara manual. |