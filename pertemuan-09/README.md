# INF105-StrukturData-250403010029-MARIA_PUTRY_PURNAMA_AZY

# Praktikum 09
## Binary Tree, DFS, dan BFS

Identitas Mahasiswa

Nama: Maria Putry Purnama Azy

NIM: 250403010029

Kelas: A

Program Studi: Teknik Informatika

## Tugas 1: Properti Binary Tree

### Hasil Output Program

![Hasil Tugas 1](screenshot_tugas1.png)

### Gambar Struktur Binary Tree

![Gambar Pohon Binary Tree](screenshot_pohon.png)

### Pertanyaan Analisis 1: Kategori Binary Tree

**Pertanyaan:**

Berdasarkan pohon yang baru saja dibangun, termasuk kategori apakah pohon tersebut (Full, Complete, Perfect, atau Skewed Binary Tree)? Jelaskan alasan teknisnya!

**Jawaban:**

Berdasarkan struktur Binary Tree yang telah dibuat, pohon tersebut tidak termasuk ke dalam kategori Full Binary Tree, Complete Binary Tree, Perfect Binary Tree, maupun Skewed Binary Tree.

Berikut penjelasan teknisnya:

1. **Full Binary Tree**

   Pohon ini bukan Full Binary Tree karena setiap node pada Full Binary Tree harus memiliki 0 atau 2 anak. Namun, pada struktur yang dibuat, node C hanya memiliki satu anak, yaitu F.

2. **Complete Binary Tree**

   Pohon ini bukan Complete Binary Tree karena semua level harus terisi penuh, kecuali level terakhir yang pengisiannya harus dari kiri ke kanan. Pada pohon ini, posisi anak kiri C kosong, sedangkan anak kanannya terisi oleh F.

3. **Perfect Binary Tree**

   Pohon ini bukan Perfect Binary Tree karena semua node internal harus memiliki dua anak dan seluruh leaf harus berada pada level yang sama. Pada struktur ini, node C hanya memiliki satu anak.

4. **Skewed Binary Tree**

   Pohon ini bukan Skewed Binary Tree karena struktur pohonnya tidak hanya memiliki satu anak pada setiap node. Node A dan B masing-masing memiliki dua anak.

**Kesimpulan:**

Berdasarkan keempat karakteristik tersebut, pohon yang dibangun tidak termasuk Full, Complete, Perfect, maupun Skewed Binary Tree. Hal ini disebabkan oleh struktur pohon yang memiliki susunan anak tidak penuh, khususnya pada node C yang hanya mempunyai satu anak di sebelah kanan.


## Tugas 2: Implementasi DFS Traversal

### Hasil Output Program

![Hasil Tugas 2](screenshot_tugas2.png)


### Pertanyaan Analisis 2: Penggunaan Post-Order Traversal

**Pertanyaan:**

Mengapa algoritma penghitungan ukuran total folder atau penghapusan direktori di sistem operasi wajib menggunakan pola Post-Order Traversal (LRN) dan bukan Pre-Order?

**Jawaban:**

Algoritma penghitungan ukuran total folder atau penghapusan direktori lebih tepat menggunakan pola Post-Order Traversal (LRN) karena proses ini harus mengunjungi dan menyelesaikan seluruh simpul anak terlebih dahulu sebelum memproses simpul induknya.

Berikut alasan teknisnya:

1. **Penghitungan Ukuran Folder**

   Sistem harus menghitung ukuran seluruh file dan subfolder terlebih dahulu. Setelah itu, ukuran setiap subfolder dijumlahkan untuk mendapatkan total ukuran folder induk.

2. **Penghapusan Direktori**

   File dan subfolder harus dihapus terlebih dahulu sebelum folder induknya. Jika folder induk dihapus lebih dahulu, folder tersebut masih memiliki isi sehingga proses penghapusan dapat mengalami kendala.

3. **Urutan Proses Lebih Tepat**

   Post-Order menggunakan urutan Left → Right → Node (LRN), yaitu simpul anak kiri dan kanan diproses terlebih dahulu, kemudian simpul induk. Sedangkan Pre-Order menggunakan urutan Node → Left → Right (NLR), sehingga simpul induk diproses lebih dahulu.

**Kesimpulan:**

Post-Order Traversal lebih tepat digunakan untuk penghitungan ukuran folder dan penghapusan direktori karena memastikan seluruh simpul anak selesai diproses sebelum simpul induknya. Dengan demikian, proses dapat berjalan lebih teratur dan hasil perhitungan menjadi akurat.




## Tugas 3: Implementasi BFS dan Rekonstruksi Pohon

### A. Hasil Output Program

![Hasil Tugas 3](screenshot_tugas3.png)

### B. Pertanyaan Analisis 3

**Pertanyaan:**

Dapatkah sebuah Binary Tree direkonstruksi secara unik jika kita hanya memiliki urutan Pre-Order dan Post-Order tanpa In-Order? Berikan contoh dua pohon berbeda yang memiliki urutan Pre-Order dan Post-Order yang sama!

**Jawaban:**

Tidak selalu. Binary Tree tidak dapat direkonstruksi secara unik jika hanya menggunakan urutan Pre-Order dan Post-Order. Hal ini karena kedua traversal tersebut belum tentu memberikan informasi yang cukup untuk menentukan posisi anak kiri dan anak kanan.

**Contoh pohon pertama:**

```text
    A
   /
  B
```

**Contoh pohon kedua:**

```text
  A
   \
    B
```

Kedua pohon memiliki struktur berbeda, tetapi menghasilkan urutan traversal yang sama:

- Pre-Order: [A, B]
- Post-Order: [B, A]

**Kesimpulan:**

Pre-Order dan Post-Order saja tidak cukup untuk merekonstruksi semua jenis Binary Tree secara unik. Informasi In-Order diperlukan untuk membantu menentukan posisi simpul kiri dan kanan.


## Tugas 4: Pengujian Otomatis (Unittest)

### Hasil Pengujian

![Hasil Unittest](screenshot_unittest.png)

### Kesimpulan

Berdasarkan pengujian menggunakan modul unittest,
seluruh 4 pengujian berhasil dijalankan dengan hasil OK.
Pengujian meliputi properti struktur Binary Tree,
DFS Traversal, BFS Traversal, dan rekonstruksi pohon.