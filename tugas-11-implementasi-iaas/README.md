# ANALISIS

## 1. Mengapa skenario ini termasuk IaaS?

Ini termasuk ke skenario IaaS, karena pada IaaS, penyedia cloud hanya menyediakan "tempat dasarnya" seperti server fisik, jaringan, dan penyimpanan. Selebihnya  diatur sendiri. Di project ini, perusahaan sendiri yang memilih sistem operasi (Ubuntu 22.04), memasang cron (pengatur jadwal) dan rsync (penyalin data), lalu membuat script backup dan provision.sh supaya backup berjalan otomatis. Karena semua yang ada di atas server dasar diatur oleh perusahaan, skenario ini termasuk IaaS.

#### Mengapa bukan PaaS?

Karena pada PaaS, sistem operasi dan runtime sudah disiapkan dan diatur oleh penyedia, jadi kita tinggal menjalankan aplikasi. Di project ini perusahaan justru memilih dan memasang sendiri tools-nya, jadi bukan PaaS.

#### Mengapa bukan SaaS?

Karena pada SaaS, kita hanya memakai aplikasi yang sudah jadi tanpa mengatur sistem atau membuat script. Di project ini perusahaan membuat sendiri solusi backup-nya, jadi bukan SaaS.

#### Pembagian tanggung jawab:

Penyedia cloud: server fisik, jaringan, storage, virtualisasi.
Perusahaan: sistem operasi (Ubuntu), runtime/tools (cron, rsync), aplikasi (script backup), dan data.

## 2. Perbedaan Docker Container dengan VM Sungguhan

Docker *container* dan Virtual Machine (VM) sama-sama bisa digunakan untuk menjalankan ruang kerja sistem yang terpisah, tetapi cara kerja keduanya berbeda.

**a. Perbedaan Pembagian Inti Sistem (Kernel)**

Docker *container* menumpang pada inti sistem operasi (kernel) milik komputer utama (*host*)-nya. *Container* hanya memisahkan jalannya aplikasi dan alat-alat pendukungnya saja, sehingga tidak punya inti sistem sendiri. Sebaliknya, VM menggunakan teknologi pembagi perangkat keras (*hypervisor*) untuk membuat komputer virtual yang utuh, sehingga setiap VM punya sistem operasi dan inti sistem sendiri secara terpisah.

Pada tugas ini, Ubuntu 22.04 dijalankan sebagai *container* lewat Docker Desktop di Windows. Karena Windows dan Linux punya inti sistem yang berbeda, *container* Ubuntu ini berjalan dengan menumpang pada inti sistem Linux bawaan yang sudah disediakan di balik layar oleh Docker Desktop, bukan memakai inti sistem Windows secara langsung.

**b. Perbedaan Beban Kerja dan Kecepatan (Overhead)**

Docker *container* jauh lebih ringan karena tidak perlu menyalakan satu sistem operasi penuh untuk setiap *container*. Hal ini membuat ukuran filenya kecil, hemat memori (RAM), dan waktu menyalakannya hanya butuh hitungan detik.

Sebaliknya, VM terasa lebih berat karena harus menyalakan satu sistem operasi lengkap dari awal setiap kali dihidupkan. Akibatnya, VM memakan kapasitas CPU dan RAM yang lebih besar serta butuh waktu lebih lama untuk siap digunakan.

**c. Kapan Memakai Container dan Kapan Memakai VM**

Docker *container* lebih cocok dipakai untuk menjalankan aplikasi web, layanan kecil yang terpisah-pisah, dan tugas otomatis ringan (seperti *backup* rutin pada tugas ini) yang butuh dijalankan cepat dan mudah dipindah ke komputer lain.

Sementara itu, VM lebih cocok dipakai saat perusahaan butuh keamanan yang benar-benar terpisah layaknya komputer fisik berbeda, ingin mengubah pengaturan inti sistem operasi secara mendalam, atau ingin menjalankan sistem operasi yang berbeda dari komputer utamanya (misalnya menjalankan server Windows di atas komputer utama Linux).

**d. Keterbatasan Simulasi Docker**

Simulasi Docker pada tugas ini belum sepenuhnya menggambarkan layanan server *cloud* (IaaS) yang asli karena *container* masih menumpang pada inti sistem komputer utama. Oleh karena itu, cara ini tidak akan cukup jika perusahaan butuh memodifikasi inti sistem Linux secara khusus (seperti mengatur aturan jaringan tingkat lanjut atau memasang penyimpanan jaringan khusus) maupun menjalankan sistem operasi yang berbeda jenisnya.

Selain itu, simulasi ini baru sebatas meniru pengaturan isi server Linux dan jadwal *backup* secara lokal di laptop. Simulasi ini belum mencakup pengaturan infrastruktur *cloud* sungguhan seperti menyewa kapasitas server, mengatur jaringan virtual, dan menghubungkan ruang penyimpanan terpisah di internet.

Berdasarkan perbedaan tersebut, Docker sudah sangat cukup untuk meniru server *backup* otomatis pada tugas ini karena prosesnya hanya memakai alat standar (`cron` dan `rsync`) tanpa perlu mengubah inti sistem. Namun untuk kebutuhan perusahaan sungguhan yang butuh kendali penuh dan keamanan tinggi, VM asli di layanan *cloud* tetap lebih tepat digunakan.

## 3. Jika benar-benar di deploy ke VM cloud
Jika skenario ini benar-benar dijalankan di server cloud sungguhan, perusahaan bisa memilih wilayah server di Indonesia, yaitu AWS Region Jakarta (`ap-southeast-3`), dengan menyewa tipe mesin dasar t3.micro (2 vCPU, 1 GB RAM) dan ruang penyimpanan (SSD) sebesar 8 GB sampai 10 GB. Sebagai tambahan, tipe generasi lama `t2.micro` tidak tersedia di Region Jakarta sehingga digantikan oleh `t3.micro` yang lebih baru dan efisien. Spesifikasi ini sudah sangat mencukupi karena beban kerjanya sangat ringan, yaitu hanya menjalankan sistem operasi Ubuntu 22.04 untuk perintah otomatis (cron) yang menyalin satu file teks kecil setiap menit. Satu hal yang perlu diperhatikan pada penerapan nyata adalah jadwal backup per menit tersebut akan membuat sekitar 1.440 folder baru dalam sehari. Jika dibiarkan menumpuk terus-menerus, ruang penyimpanan VM bisa cepat penuh, sehingga file cadangan lama sebaiknya dihapus secara berkala atau dipindahkan ke tempat penyimpanan khusus seperti Amazon S3.

Apabila masa gratis (Free Tier) AWS sudah habis dan server dibiarkan menyala penuh 24 jam setiap hari, perkiraan biaya bulanannya di Region Jakarta adalah sekitar $14,20 per bulan (sekitar Rp230 ribuan). Biaya ini sudah mencakup sewa mesin server (`t3.micro`) sekitar $9,6 per bulan, biaya penyimpanan SSD 10 GB sekitar $1 per bulan, serta biaya sewa alamat IP publik aktif sekitar $3,6 per bulan. Agar pengeluaran lebih hemat setelah keluar dari batas free tier, perusahaan bisa mengambil paket langganan tahunan (Savings Plans) yang dapat memotong biaya sewa mesin hingga 30–40%.