# INF105-StrukturData-250403010029-MARIA_PUTRY_PURNAMA_AZY

# Praktikum 09
## Binary Tree, DFS, dan BFS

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