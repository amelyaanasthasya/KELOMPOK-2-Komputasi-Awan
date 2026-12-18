# LINK APLIKASI AKTIF + ANALISIS

## 1. Informasi Deployment

Nama Aplikasi: FoodGo
Nama Kelompok: Kelompok 2
Platform PaaS: PythonAnywhere
Bahasa Pemrograman: Python
Framework: Flask
URL Aplikasi: https://amelyaanasthasya.pythonanywhere.com/
Status Deployment: Berhasil

Aplikasi FoodGo berhasil di-deploy menggunakan layanan Platform as a Service (PaaS) melalui PythonAnywhere. Aplikasi dapat diakses secara online melalui browser tanpa harus menjalankan server lokal.

**Hasil Deplpyment**

Aplikasi FoodGo telah berhasil dijalankan melalui platform PythonAnywhere dan dapat diakses secara online melalui browser.

![alt text](bukti/assets/hasil_deploy.png)

- Platform: PythonAnywhere
- URL Aplikasi: https://amelyaanasthasya.pythonanywhere.com/

## 2. Analasisi PAAS & IAAS

Platform as a Service (PaaS) memberikan kemudahan kepada pengembang untuk menjalankan aplikasi tanpa harus mengelola infrastruktur server secara langsung.

Berbeda dengan Infrastructure as a Service (IaaS), pada PaaS sebagian besar pengelolaan infrastruktur diserahkan kepada penyedia layanan.

**Tabel Perbandingan Tanggung Jawab**

| Aspek | Tanggung jawab pengembang | Tanggung jawab platform PAAS |
|---|---|---|
| Source code | Menulis dan memperbaiki kode aplikasi | Menyediakan lingkungan untuk menjalankan aplikasi |
| Library aplikasi | Menentukan dan menginstal dependencies aplikasi | Menyediakan lingkungan Python |
| Sistem operasi | Tidak mengelola OS server | Mengelola sistem operasi server |
| Keamanan server | Menjaga keamanan kode dan aplikasi | Mengelola keamanan infrastruktur |
| Patching OS | Tidak melakukan pembaruan OS server | Mengelola pembaruan dan patching OS |
| Web server | Tidak mengelola server fisik dan instalasinya | Menyediakan lingkungan hosting aplikasi |
| Deployment | Menyiapkan aplikasi dan konfigurasi yang diperlukan | Menyediakan layanan untuk menjalankan aplikasi|
| HTTPS | Menggunakan URL dan konfigurasi yang disediakan | Menyediakan dukungan HTTPS pada layanan |

## 3. Apa yang Terjadi Jika Aplikasi Membutuhkan Library Sistem Operasi Khusus?

Jika aplikasi membutuhkan library sistem operasi khusus, driver tertentu, atau konfigurasi sistem yang tidak didukung oleh platform PaaS, aplikasi mungkin tidak dapat berjalan dengan baik.

Hal tersebut terjadi karena pengguna PaaS memiliki keterbatasan dalam mengakses dan mengubah sistem operasi server.

Dalam kondisi tersebut, penggunaan Infrastructure as a Service (IaaS) atau kontainer dengan konfigurasi khusus lebih tepat karena pengembang memiliki kendali lebih besar terhadap lingkungan sistem operasi, instalasi library, driver, dan konfigurasi server.

Dengan demikian, PaaS lebih cocok untuk aplikasi yang menggunakan lingkungan standar, sedangkan IaaS atau kontainer custom lebih sesuai untuk aplikasi yang membutuhkan pengaturan infrastruktur secara khusus.

## 4. Kesimpulan

Berdasarkan implementasi yang telah dilakukan, aplikasi FoodGo berhasil dijalankan secara online menggunakan platform PythonAnywhere sebagai layanan PaaS.

Penggunaan PaaS mempermudah proses deployment karena pengembang tidak perlu mengelola sistem operasi server dan infrastruktur secara manual. Pengembang dapat lebih berfokus pada pengembangan kode aplikasi, sedangkan pengelolaan infrastruktur ditangani oleh penyedia layanan.

Dengan demikian, PaaS menjadi salah satu solusi cloud computing yang memudahkan proses pengembangan dan penerapan aplikasi berbasis web.