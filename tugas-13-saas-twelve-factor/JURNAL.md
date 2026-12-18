# Jurnal Proses — Tugas 13

## Proses audit
- Pelanggaran yang ditemukan pertama kali vs yang baru ketemu setelah diskusi ulang: Yang langsung terlihat sejak awal adalah data rahasia (DATABASE_URL dan PAYMENT_API_KEY) yang ditulis langsung di dalam kode, pustaka requests yang belum punya daftar versi (requirements.txt), serta lokasi file log pribadi (LOG_PATH). Setelah dicek dan didiskusikan ulang, baru disadari bahwa alamat layanan pembayaran (PAYMENT_API_URL) juga masih tertulis langsung di dalam fungsi, dan perintah print() di bagian bawah ikut menampilkan kata sandi DATABASE_URL secara utuh ke layar.

## Proses perbaikan
- Kendala saat membuat `fixed_app.py`: Sempat bingung apakah harus memakai Docker atau cukup venv di VS Code, mengalami kendala perintah python yang tidak terbaca oleh Windows (akhirnya diatasi dengan py), salah ketik request==2.32.3 (kurang huruf s) di requirements.txt, file fixed_app.py sempat kosong saat pertama kali dijalankan, serta file bad_app.py sempat tidak sengaja terubah sehingga perlu dikembalikan ke kondisi awal.

## Log Penggunaan AI (Level 2)

> Wajib diisi sesuai kebijakan Level 2 di [`../RUBRIK-UMUM.md`](../RUBRIK-UMUM.md). Tulis "Tidak memakai AI" pada baris pertama jika memang tidak dipakai. Hanya untuk brainstorming ide/outline — bukan untuk kode/analisis/teks akhir.

| Tanggal | Tool AI | Prompt yang diberikan | Ringkasan saran/ide AI | Bagaimana diolah jadi tulisan/kode sendiri |
|---|---|---|---|---|
| 18 Desember 2026 | ChatGPT | Bagaimana cara memulai pengerjaan Tugas 13 SaaS & step by step  pengerjaannya | AI memberikan panduan persiapan pengerjaan tugas secara bertahap, mulai dari mengunduh repository GitHub dosen, menemukan folder repository di laptop, hingga membuka folder project menggunakan VS Code. | Mengikuti panduan yang diberikan untuk menyiapkan repository dan membuka project lalu mengerjakannya. |
| 18 Desember 2026 | Gemini | Menanyakan arti error "Python was not found" di Windows saat membuat venv. | Menyarankan mencoba perintah py atau mematikan App execution aliases untuk Python di pengaturan Windows. | Dicoba menggunakan py -m venv venv hingga berhasil aktif dan lanjut ke instalasi pustaka. |
| 18 Desember 2026 | Gemini | Apakah harus memakai Docker atau cukup venv. | Menyarankan penggunaan Python venv langsung di VS Code karena lebih ringan dan tetap sesuai dengan kriteria isolasi dependency. | Diterapkan langsung pada folder tugas-13-saas-twelve-factor menggunakan terminal VS Code. |