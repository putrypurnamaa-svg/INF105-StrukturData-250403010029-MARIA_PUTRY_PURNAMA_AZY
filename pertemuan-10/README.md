# PRAKTIKUM 10 – BINARY SEARCH TREE (BST)

## Identitas Mahasiswa

| Keterangan | Data |
|---|---|
| Nama | Maria Putry Purnama Azy |
| NIM | 250403010029 |
| Kelas | A |
| Mata Kuliah | Struktur Data |
| Pertemuan | 10 |

## 1. Deskripsi Praktikum

Pada praktikum ini dilakukan implementasi struktur data Binary Search Tree (BST) menggunakan bahasa pemrograman Python.

Binary Search Tree merupakan struktur data berbentuk pohon biner yang memiliki aturan:
- Nilai pada subtree kiri lebih kecil daripada node induk.
- Nilai pada subtree kanan lebih besar daripada node induk.

Praktikum ini mencakup operasi Insert, Search, Inorder Traversal, Delete, perhitungan tinggi pohon, Balance Factor, dan rotasi AVL.

---

## 2. Tugas 1 – Implementasi Binary Search Tree

Data yang dimasukkan:

`[50, 30, 70, 20, 40, 60, 80]`

**Diagram Struktur Binary Search Tree:**

```text
          50
        /    \
      30      70
     /  \    /  \
   20   40  60   80
```

**Hasil pengujian:**
- Inorder Traversal: `[20, 30, 40, 50, 60, 70, 80]`
- Pencarian angka 40: `True`
- Pencarian angka 99: `False`

Hasil tersebut membuktikan bahwa BST dapat menyimpan data sesuai aturan dan menampilkan data secara terurut menggunakan Inorder Traversal.

**Screenshot Tugas 1:**

![Screenshot Tugas 1](screenshot_tugas1.png)


---

## 3. Tugas 2 – Operasi Penghapusan Node (Delete)

Pengujian dilakukan menggunakan tiga kasus penghapusan.

### Kasus 1 – Leaf Node

Menghapus node 20 yang tidak memiliki anak.

**Diagram sebelum penghapusan:**

```text
          50
        /    \
      30      70
     /  \    /  \
   20   40  60   80
```

**Diagram setelah menghapus 20:**

```text
          50
        /    \
      30      70
        \    /  \
        40  60   80
```

Hasil Inorder:

`[30, 40, 50, 60, 70, 80]`

### Kasus 2 – Node dengan Satu Anak

Menghapus node 30 setelah node 20 dihapus.

**Diagram sebelum penghapusan:**

```text
          50
        /    \
      30      70
        \    /  \
        40  60   80
```

**Diagram setelah menghapus 30:**

```text
          50
        /    \
      40      70
             /  \
            60   80
```

Hasil Inorder:

`[40, 50, 60, 70, 80]`

### Kasus 3 – Node dengan Dua Anak

Menghapus node 50 yang memiliki dua anak. Node pengganti menggunakan In-Order Successor, yaitu nilai terkecil pada subtree kanan.

**Diagram sebelum penghapusan:**

```text
          50
        /    \
      40      70
             /  \
            60   80
```

**Diagram setelah menghapus 50:**

```text
          60
        /    \
      40      70
                \
                 80
```

Hasil Inorder:

`[40, 60, 70, 80]`

**Kesimpulan Tugas 2:**

Ketiga kasus penghapusan berhasil dilakukan tanpa merusak aturan Binary Search Tree.

**Screenshot Hasil Tugas 2:**

![Screenshot Tugas 2](screenshot_tugas2.png)

---

## 4. Tugas 3 – Analisis Tinggi Pohon dan Balance Factor
---

## 4. Tugas 3 – Analisis Tinggi Pohon dan Balance Factor

Pada tugas ini dilakukan perbandingan antara BST seimbang dan BST miring (skewed).

Data yang digunakan:
- BST seimbang: `[40, 20, 60, 10, 30, 50, 70]`
- BST miring: `[10, 20, 30, 40, 50, 60, 70]`

### A. Diagram BST Seimbang

```text
          40
        /    \
      20      60
     /  \    /  \
   10   30  50   70
```

### B. Diagram BST Miring Sebelum Rotasi

```text
   10
     \
      20
        \
         30
           \
            40
              \
               50
                 \
                  60
                    \
                     70
```

### C. Diagram Setelah Left Rotation pada Root

```text
       20
      /  \
    10    30
            \
             40
               \
                50
                  \
                   60
                     \
                      70
```

**Hasil pengujian:**

| Pengujian | Tinggi Pohon | Balance Factor |
|---|---:|---:|
| BST seimbang | 2 | 0 |
| BST miring sebelum rotasi | 6 | -6 |
| BST setelah Left Rotation | 5 | -4 |

Inorder Traversal setelah rotasi:

`[10, 20, 30, 40, 50, 60, 70]`

**Analisis:**

BST seimbang memiliki tinggi pohon yang lebih kecil dibandingkan BST miring. BST miring memiliki tinggi lebih besar karena data dimasukkan secara berurutan.

Setelah dilakukan Left Rotation, tinggi pohon berkurang dari 6 menjadi 5. Hal ini menunjukkan bahwa rotasi dapat membantu memperbaiki bentuk pohon, meskipun satu kali rotasi belum tentu membuat pohon seimbang sepenuhnya.

**Screenshot Tugas 3:**

![Screenshot Tugas 3](screenshot_tugas3.png)

---

## 5. Tugas 4 – Simulasi Empat Kasus Rotasi AVL

Pada tugas ini dilakukan simulasi empat jenis rotasi untuk memperbaiki ketidakseimbangan pada pohon.

### A. Kasus LL (Left-Left)

Menggunakan Right Rotation.

**Sebelum rotasi:**

```text
       30
      /
    20
   /
 10
```

**Setelah Right Rotation:**

```text
     20
    /  \
   10   30
```

### B. Kasus RR (Right-Right)

Menggunakan Left Rotation.

**Sebelum rotasi:**

```text
 10
   \
    20
      \
       30
```

**Setelah Left Rotation:**

```text
     20
    /  \
   10   30
```

### C. Kasus LR (Left-Right)

Menggunakan Left Rotation pada subtree kiri, kemudian Right Rotation pada root.

**Sebelum rotasi:**

```text
      30
     /
   10
     \
      20
```

**Setelah rotasi LR:**

```text
     20
    /  \
   10   30
```

### D. Kasus RL (Right-Left)

Menggunakan Right Rotation pada subtree kanan, kemudian Left Rotation pada root.

**Sebelum rotasi:**

```text
 10
   \
    30
   /
 20
```

**Setelah rotasi RL:**

```text
     20
    /  \
   10   30
```

**Hasil pengujian:**

| Kasus | Jenis Rotasi | Hasil Inorder | Root |
|---|---|---|---:|
| LL | Right Rotation | `[10, 20, 30]` | 20 |
| RR | Left Rotation | `[10, 20, 30]` | 20 |
| LR | Left + Right Rotation | `[10, 20, 30]` | 20 |
| RL | Right + Left Rotation | `[10, 20, 30]` | 20 |

Hasil tersebut menunjukkan bahwa keempat jenis rotasi berhasil dilakukan. Urutan Inorder tetap terurut dan root dari setiap pohon menjadi 20.

**Screenshot Tugas 4:**

![Screenshot Tugas 4](screenshot_tugas4.png)

---

## 6. Pengujian Unit Test

Pengujian dilakukan menggunakan perintah berikut dari dalam folder `pertemuan-10`:

```powershell
py -m unittest -v test_praktikum_10.py
```

Pengujian mencakup lima bagian:

1. Pengujian Insert dan Inorder Traversal.
2. Pengujian Search.
3. Pengujian Delete pada tiga kasus.
4. Pengujian tinggi pohon dan Balance Factor.
5. Pengujian rotasi AVL.

**Hasil yang diharapkan apabila seluruh pengujian berhasil:**

```text
test_avl_rotations ... ok
test_delete_all_cases ... ok
test_insert_and_inorder ... ok
test_search ... ok
test_skewed_vs_balanced_height ... ok

Ran 5 tests

OK
```

**Screenshot Unit Test:**

![Screenshot Unit Test](screenshot_unittest.png)

---

## 7. Jawaban Pertanyaan Analisis

### 1. Mengapa Inorder Traversal selalu menghasilkan data terurut menaik meskipun urutan penyisipan berbeda?

Inorder Traversal menghasilkan data terurut menaik karena Binary Search Tree memiliki aturan bahwa nilai pada subtree kiri lebih kecil daripada node induk, sedangkan nilai pada subtree kanan lebih besar.

Inorder Traversal mengunjungi node dengan urutan Left – Node – Right. Dengan mengikuti urutan tersebut, data akan ditampilkan dari nilai terkecil hingga terbesar meskipun urutan penyisipannya berbeda.

### 2. Di manakah letak In-Order Predecessor dan mengapa penggantian dengan Successor atau Predecessor tetap menjaga aturan BST?

In-Order Predecessor adalah nilai terbesar yang berada pada subtree kiri dari node yang akan dihapus. Sementara itu, In-Order Successor adalah nilai terkecil yang berada pada subtree kanan.

Keduanya dapat digunakan untuk menggantikan node yang memiliki dua anak karena nilai penggantinya tetap sesuai dengan aturan BST. Dengan demikian, urutan nilai pada Binary Search Tree tetap terjaga.

### 3. Mengapa std::map pada C++ dan TreeMap pada Java menggunakan Red-Black Tree dibandingkan AVL Tree?

Red-Black Tree dipilih karena memiliki keseimbangan yang baik antara operasi pencarian, penyisipan, dan penghapusan data.

AVL Tree memiliki keseimbangan yang lebih ketat sehingga pencarian dapat lebih cepat dalam beberapa kondisi. Namun, AVL Tree dapat membutuhkan lebih banyak proses rotasi ketika data ditambahkan atau dihapus.

Red-Black Tree memiliki aturan keseimbangan yang lebih fleksibel sehingga proses penyisipan dan penghapusan umumnya membutuhkan lebih sedikit penyesuaian. Oleh karena itu, Red-Black Tree menjadi pilihan yang baik untuk struktur penyimpanan data seperti std::map dan TreeMap.

---

## 8. Kesimpulan

Berdasarkan praktikum yang telah dilakukan, dapat disimpulkan bahwa Binary Search Tree merupakan struktur data yang dapat digunakan untuk menyimpan dan mengelola data secara terurut.

Operasi Insert, Search, Inorder Traversal, dan Delete dapat dilakukan sesuai aturan BST. Selain itu, tinggi pohon dan Balance Factor dapat digunakan untuk mengetahui kondisi keseimbangan pohon.

Melalui simulasi rotasi LL, RR, LR, dan RL, dapat dipahami bahwa rotasi merupakan salah satu cara untuk memperbaiki struktur pohon tanpa mengubah urutan data BST.

## Repository GitHub

[INF105-StrukturData – Praktikum 10](https://github.com/putrypurnamaa-svg/INF105-StrukturData-250403010029-MARIA_PUTRY_PURNAMA_AZY/tree/main/pertemuan-10)
