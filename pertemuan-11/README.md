# PRAKTIKUM 11 – GRAPH

## Identitas Mahasiswa

- **Nama:** Maria Putry Purnama Azy
- **NIM:** 250403010029
- **Kelas:** A
- **Mata Kuliah:** Struktur Data
- **Pertemuan:** 11
- **Materi:** Graph

## Pendahuluan

Pada praktikum pertemuan 11 ini, dilakukan pembelajaran mengenai struktur data Graph menggunakan bahasa pemrograman Python. Graph merupakan struktur data yang terdiri dari simpul (*vertex*) dan sisi (*edge*) yang digunakan untuk menggambarkan hubungan antarobjek.

Dalam praktikum ini, graph diimplementasikan menggunakan dua metode, yaitu Adjacency Matrix dan Adjacency List. Selain itu, diterapkan algoritma Breadth First Search (BFS), Depth First Search (DFS), pendeteksian siklus (*Cycle Detection*), dan pencarian jalur terpendek (*Shortest Path*). Pada akhir praktikum, dilakukan pengujian program menggunakan Unit Testing untuk memastikan fungsi-fungsi berjalan dengan baik.

Untuk mendukung proses penelusuran graf menggunakan BFS, dibuat implementasi LinkedQueue berbasis Linked List. LinkedQueue memiliki kompleksitas waktu O(1) untuk operasi *enqueue* (menambahkan data) dan *dequeue* (mengambil data). Hal ini membuat proses BFS lebih efisien karena penambahan dan pengambilan simpul tidak perlu menelusuri seluruh antrean.

---

## TUGAS 1 – GRAPH MATRIX

### 1. Deskripsi Tugas

Membuat class `GraphMatrix` menggunakan adjacency matrix untuk merepresentasikan hubungan antar simpul. Program memiliki beberapa fungsi, yaitu menambahkan sisi (*add_edge*), menghapus sisi (*remove_edge*), memeriksa hubungan antar simpul (*is_adjacent*), memvalidasi simpul, dan menampilkan matriks ketetanggaan.

Pengujian dilakukan menggunakan 5 simpul, yaitu 0, 1, 2, 3, dan 4, dengan hubungan antar simpul yang telah ditentukan.

### 2. Hasil Output

![Hasil Graph Matrix](screenshots/tugas1_graph_matrix.png)

**Penjelasan Hasil Output:**

Berdasarkan hasil output, program berhasil menampilkan adjacency matrix yang terdiri dari 5 simpul. Angka `1` menunjukkan bahwa terdapat hubungan antara dua simpul, sedangkan angka `0` menunjukkan bahwa tidak terdapat hubungan.

Pada pengujian koneksi, simpul 0 dan 1 menghasilkan nilai `True`, artinya kedua simpul saling terhubung. Sementara itu, simpul 0 dan 4 menghasilkan nilai `False`, karena tidak memiliki hubungan secara langsung.

### 3. Analisis

Adjacency Matrix menggunakan tabel berbentuk matriks dua dimensi untuk menyimpan hubungan antar simpul. Setiap baris dan kolom mewakili simpul dalam graf. Metode ini memudahkan pemeriksaan hubungan antar dua simpul karena cukup melihat nilai pada posisi matriks yang sesuai.

Pada graf tidak berarah, matriks memiliki bentuk simetris terhadap diagonal utama karena hubungan antar simpul berlaku dua arah. Sedangkan pada graf berarah, hubungan tidak harus simetris karena sisi hanya berlaku sesuai arah yang ditentukan.

---

## TUGAS 2 – GRAPH LIST, BFS, DAN DFS

### 1. Deskripsi Tugas

Membuat class `GraphList` menggunakan adjacency list untuk menyimpan hubungan antar simpul. Program juga menerapkan dua algoritma penelusuran graf, yaitu Breadth First Search (BFS) dan Depth First Search (DFS).

Pengujian menggunakan beberapa kota, yaitu Malang, Surabaya, Blitar, Gresik, Mojokerto, dan Kediri. Setiap kota memiliki hubungan sesuai sisi yang telah ditentukan dalam program.

### 2. Hasil Output

![Hasil Graph List dan BFS DFS](screenshots/tugas2_graph_list.png)

**Penjelasan Hasil Output:**

Program berhasil menampilkan daftar hubungan antar kota menggunakan adjacency list.

Hasil BFS dari Malang adalah:

`['Malang', 'Surabaya', 'Blitar', 'Gresik', 'Mojokerto', 'Kediri']`

Hasil tersebut menunjukkan bahwa BFS mengunjungi simpul berdasarkan tingkat kedekatan. Kota yang memiliki hubungan langsung dengan Malang dikunjungi terlebih dahulu sebelum melanjutkan ke kota berikutnya.

Sementara itu, hasil DFS adalah:

`['Malang', 'Surabaya', 'Gresik', 'Mojokerto', 'Kediri', 'Blitar']`

DFS melakukan penelusuran dengan mengikuti satu jalur sedalam mungkin sebelum kembali untuk mengunjungi simpul lainnya.

### 3. Analisis

Pada algoritma BFS, perintah `visited.add(neighbor)` harus dilakukan ketika simpul dimasukkan ke dalam queue (enqueue) agar simpul tersebut langsung ditandai sebagai sudah ditemukan.

Jika penandaan dilakukan saat simpul dikeluarkan (dequeue), simpul yang sama masih dapat dimasukkan ke dalam queue berkali-kali melalui hubungan dari simpul lainnya. Hal ini menyebabkan antrean berisi data duplikat dan membuat proses penelusuran menjadi tidak efisien.

Oleh karena itu, penandaan saat enqueue membantu mencegah kunjungan berulang, menghemat penggunaan memori, dan memastikan proses BFS berjalan dengan benar.

---

## TUGAS 3 – CYCLE DETECTION DAN SHORTEST PATH

### 1. Deskripsi Tugas

Menambahkan dua fungsi pada class `GraphList`, yaitu `has_cycle_undirected()` untuk mendeteksi adanya siklus pada graf tidak berarah dan `shortest_path_bfs(start, goal)` untuk mencari jalur terpendek menggunakan algoritma BFS.

Pengujian dilakukan pada graf kota yang telah dibuat pada Tugas 2, khususnya untuk mengetahui apakah graf memiliki siklus dan mencari jalur terpendek dari Malang menuju Kediri.

### 2. Hasil Output

![Hasil Cycle Detection dan Shortest Path](screenshots/tugas3_cycle_shortest.png)

**Penjelasan Hasil Output:**

Pada bagian cycle detection, program menghasilkan nilai `True`. Artinya, graf yang digunakan memiliki siklus atau jalur yang membentuk putaran melalui beberapa simpul.

Pada pencarian jalur terpendek dari Malang menuju Kediri, program menghasilkan jalur:

`['Malang', 'Blitar', 'Kediri']`

Dengan jumlah hop sebanyak `2`. Artinya, terdapat dua sisi yang harus dilewati, yaitu dari Malang menuju Blitar, kemudian dari Blitar menuju Kediri.

### 3. Analisis

Algoritma BFS dapat menemukan jalur terpendek pada graf tidak berbobot karena melakukan penelusuran berdasarkan tingkat jarak dari simpul awal. BFS akan mengunjungi semua simpul yang memiliki jarak satu sisi terlebih dahulu, kemudian dilanjutkan ke simpul dengan jarak dua sisi, dan seterusnya.

Dengan cara tersebut, ketika BFS menemukan simpul tujuan, jalur yang ditemukan memiliki jumlah sisi paling sedikit.

Sementara itu, DFS melakukan penelusuran dengan mengikuti satu jalur sedalam mungkin sebelum kembali ke simpul sebelumnya. Karena DFS tidak memprioritaskan jumlah sisi atau jarak, jalur yang ditemukan belum tentu merupakan jalur terpendek.

Jumlah *hop* dihitung berdasarkan banyaknya sisi yang dilewati, bukan jumlah simpul yang terdapat dalam jalur. Oleh karena itu, jalur Malang–Blitar–Kediri memiliki tiga simpul, tetapi hanya dua *hop*.

## TUGAS 4 – UNIT TESTING

### 1. Deskripsi Tugas

Melakukan pengujian terhadap fungsi-fungsi yang telah dibuat menggunakan modul `unittest` pada Python. Pengujian dilakukan untuk memastikan setiap fungsi pada GraphMatrix dan GraphList berjalan sesuai dengan ketentuan.

Perintah yang digunakan untuk menjalankan pengujian:

```powershell
py -m unittest -v test_praktikum_11.py
```

### 2. Hasil Output

![Hasil Unit Testing Bagian 1](screenshots/tugas4_unit_testing_1.png)

![Hasil Unit Testing Bagian 2](screenshots/tugas4_unit_testing_2.png)

**Penjelasan Hasil Output:**

Berdasarkan hasil pengujian, terdapat 19 test case yang berhasil dijalankan. Seluruh pengujian menunjukkan status `ok`. Pada bagian akhir, program menampilkan:

`Ran 19 tests in 0.012s`

Kemudian muncul tulisan `OK`. Hasil tersebut menunjukkan bahwa seluruh 19 pengujian berhasil dilewati tanpa ditemukan kesalahan.

### 3. Analisis

Unit Testing digunakan untuk memeriksa apakah setiap fungsi dalam program telah berjalan sesuai dengan yang diharapkan. Pengujian mencakup penambahan dan penghapusan sisi, pemeriksaan hubungan simpul, BFS, DFS, pendeteksian siklus, serta pencarian jalur terpendek.

Keberhasilan seluruh 19 pengujian menunjukkan bahwa implementasi GraphMatrix dan GraphList telah berjalan sesuai dengan skenario pengujian yang dibuat. Dengan adanya pengujian ini, kesalahan pada program dapat diketahui lebih awal sebelum program digunakan lebih lanjut.

---

## KESIMPULAN

Berdasarkan praktikum pertemuan 11, dapat disimpulkan bahwa Graph merupakan salah satu struktur data yang digunakan untuk menggambarkan hubungan antarobjek melalui simpul (*vertex*) dan sisi (*edge*).

Melalui praktikum ini, telah dipelajari penggunaan Adjacency Matrix dan Adjacency List, serta penerapan algoritma BFS dan DFS untuk melakukan penelusuran graf. Selain itu, berhasil diterapkan pendeteksian siklus dan pencarian jalur terpendek menggunakan BFS.

Hasil pengujian menunjukkan bahwa seluruh 19 test case berhasil dijalankan. Dengan demikian, program yang dibuat telah berhasil menjalankan fungsi-fungsi yang diuji pada praktikum ini.

---


## GITHUB REPOSITORY

Repository:
[INF105-StrukturData-250403010029-MARIA_PUTRY_PURNAMA_AZY](https://github.com/putrypurnamaa-svg/INF105-StrukturData-250403010029-MARIA_PUTRY_PURNAMA_AZY)

Folder Praktikum 11:
[pertemuan-11](https://github.com/putrypurnamaa-svg/INF105-StrukturData-250403010029-MARIA_PUTRY_PURNAMA_AZY/tree/main/pertemuan-11)