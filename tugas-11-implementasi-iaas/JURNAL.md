# Jurnal Proses — Tugas 11

## Pemilihan skenario otomasi
- Skenario dipilih & alasan:

**Skenario yang dipilih**: Backup otomatis terjadwal.

**Alasan**: Skenario ini dipilih karena backup merupakan proses penting untuk menjaga keamanan dan ketersediaan data perusahaan. Dengan menggunakan cron dan rsync, proses pencadangan dapat dilakukan secara otomatis setiap satu menit tanpa harus menyalin file secara manual.

## Kendala saat build/run
- **Kendala**: Pada awal proses build, Docker mengalami kegagalan koneksi karena Docker Engine belum berjalan atau belum terhubung.

- **Penyelesaian**: Membuka Docker Desktop dan menunggu hingga Docker Engine aktif. Setelah itu, perintah docker build -t foodgo-custom-vm . berhasil dijalankan tanpa kendala.

## Bukti otomasi berjalan
- Ringkasan hasil (detail lengkap di folder bukti/):

**Hasil**: Container foodgo-custom-vm berhasil berjalan dengan status Up. Script provision.sh berhasil dijalankan dan layanan cron aktif.

Folder /data/backup berhasil dibuat dan menghasilkan beberapa folder backup secara otomatis setiap satu menit.

Setiap folder backup berisi file data-perusahaan.txt yang disalin dari folder /data/penting.

File provision.log mencatat aktivitas backup dengan status berhasil secara berkala.

## Log Penggunaan AI (Level 2)

> Wajib diisi sesuai kebijakan Level 2 di [`../RUBRIK-UMUM.md`](../RUBRIK-UMUM.md). Tulis "Tidak memakai AI" pada baris pertama jika memang tidak dipakai. Hanya untuk brainstorming ide/outline — bukan untuk kode/analisis/teks akhir.

| Tanggal | Tool AI | Prompt yang diberikan | Ringkasan saran/ide AI | Bagaimana diolah jadi tulisan/kode sendiri |
|---|---|---|---|---|
| 12 Desember 2006 | Gemini | Estimasi spesifikasi dan biaya VM AWS EC2 di luar Free Tier untuk skenario backup ini. | Rekomendasi pakai t3.micro (1 GB RAM, 8–10 GB SSD) di Region Jakarta dengan estimasi sekitar $14,20/bulan, plus catatan soal folder backup per menit yang bisa cepat menumpuk.| Pakai data spesifikasi dan estimasi biayanya sebagai acuan, lalu ditulis ulang jadi paragraf dengan bahasa sendiri di README.md. |
| 12 Desember 2006 | Chat GPT | Aspek yang perlu dibahas dalam perbedaan Docker Container dan VM | Mengidentifikasi topik isolasi kernel, overhead, penggunaan container dan VM, serta keterbatasan simulasi Docker. | Mempelajari setiap aspek dan mengembangkan pemahaman berdasarkan dokumentasi serta hasil implementasi kelompok. |