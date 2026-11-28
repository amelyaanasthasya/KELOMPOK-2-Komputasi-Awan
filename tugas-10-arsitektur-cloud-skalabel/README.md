# ANALISIS

## 1. Bukti distribusi beban (angka request per instance) dari load test horizontal.
#### 1. Horizontal Scaling (3 instance)
![alt text](bukti/assets/horizontalScaling_3.png)
 **Analisis:** Berdasarkan hasil pengujian, 300 request terbagi secara merata ke tiga instance. Masing-masing instance menangani 100 request. Hal ini menunjukkan bahwa Nginx berhasil mendistribusikan permintaan ke seluruh instance yang tersedia tanpa ada request yang gagal.

 #### 2. Horizontal Scaling (4 instance)
 ![alt text](bukti/assets/horizontalScaling_4.png)
 **Analisis:** Setelah jumlah instance ditambah menjadi empat, distribusi 300 request juga terbagi secara merata, yaitu masing-masing instance menangani 75 request. Hasil ini menunjukkan bahwa penambahan instance membuat beban kerja terbagi ke lebih banyak server sehingga setiap instance menangani jumlah permintaan yang lebih sedikit.


## 2. Perbandingan hasil Horizontal Scaling vs Vertical Scaling
Berdasarkan hasil pengujian, terdapat perbedaan performa antara horizontal scaling dan vertical scaling dalam menangani 300 request.

| Pengukuran | Horizontal 3 instance | Horizontal 4 instance | Vertikal 1 |
|---|---|---|---|
| Jumlah instance | 3 | 4 | 1 |
| CPU | Tidak ditentukan | Tidak ditentukan | 2 core |
| Memori | Tidak ditentukan | Tidak ditentukan | 1 GB |
| Total request | 300 | 300 | 300 |
| Request berhasil | 300 | 300 | 300 |
| Request gagal | 0 | 0 | 0 |
| Waktu pengujian | 1,42 detik | 1,03 detik | 1,94 detik |
| Distribusi request | 100 per instance | 75 per instance | 300 pada app1 |

Berdasarkan tabel, horizontal scaling dengan empat instance memperoleh waktu pengujian tercepat, yaitu 1,03 detik. Horizontal scaling dengan tiga instance membutuhkan waktu 1,42 detik, sedangkan vertical scaling membutuhkan waktu 1,94 detik.

Pada horizontal scaling, request dibagi ke beberapa instance menggunakan Nginx Load Balancer sehingga setiap instance menangani sebagian beban. Sementara itu, pada vertical scaling seluruh request ditangani oleh satu instance, yaitu app1, meskipun batas resourcenya lebih besar.

Jadi, berdasarkan hasil simulasi, horizontal scaling lebih sesuai untuk menghadapi fenomena thundering herd seperti pada kasus TicketGo, yaitu ketika banyak pengguna mengakses sistem secara bersamaan dalam waktu singkat. Hal ini karena beban request dapat didistribusikan ke beberapa instance sehingga tidak seluruhnya bergantung pada satu server saja. Dengan demikian, penambahan instance dapat membantu meningkatkan kemampuan sistem dalam menangani lonjakan request secara bersamaan.

Namun, hasil pengujian ini hanya dilakukan satu kali dengan kondisi lokal menggunakan Docker Compose, sehingga belum dapat sepenuhnya menggambarkan performa sistem dalam kondisi trafik sebenarnya yang mencapai satu juta pengguna.

## 3. Keterbatasan simulasi 
**Cara Tambah Server**: Di simulasi ini, kita harus mengubah file pengaturan secara manual lalu menghidupkan ulang sistem setiap kali ingin menambah atau mengurangi server, sedangkan di cloud asli (seperti AWS), server bertambah dan berkurang secara otomatis berdasarkan metrik beban kerja (seperti penggunaan CPU dan jumlah request) tanpa campur tangan manusia. Agar proses ini bisa berjalan otomatis di sistem kita, dibutuhkan Alat Pemantau (Metric Collector) untuk memantau kesibukan CPU, memori, dan jumlah pengunjung secara real time, serta pengatur otomatis (Auto Scaler) yang bertugas mengambil keputusan berdasarkan batas tertentu (misalnya otomatis menambah server baru saat CPU melewati 70% dan menghapusnya kembali saat sepi).

**Secara Kapasitas Komputer:** Semua server tiruan pada simulasi ini menumpang di satu laptop yang sama sehingga tenaganya terbatas dan rentan mati total jika laptop bermasalah, sedangkan di cloud asli server dijalankan di banyak komputer besar yang terpisah agar jauh lebih kuat serta tetap berjalan meski ada satu komputer yang rusak. Untuk membuat otomatis pembagian kapasitas di banyak server tersebut, dibutuhkan pembagi beban (Load Balancer) yang secara otomatis mengenali server-server baru yang aktif dan membagi rata trafik pengunjung tanpa perlu mengubah daftar alamat server secara manual

**Secara Penanganan Gangguan:** Pada simulasi ini daftar alamat server ditulis tetap di dalam pengaturan sehingga sistem tidak bisa pulih sendiri jika ada server yang gagal, sedangkan cloud asli bisa mendeteksi server yang error dan langsung menggantinya tanpa membuat aplikasi berhenti. Agar sistem kita bisa melakukan pemulihan otomatis seperti itu, dibutuhkan pengecek kesehatan (Health Check) yang rutin memeriksa kondisi tiap server sehingga jika ada yang bermasalah, trafik langsung dialihkan ke server yang sehat dan sistem otomatis membuatkan server pengganti yang baru.
