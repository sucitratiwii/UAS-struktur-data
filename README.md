# Sistem Manajemen Pelayanan Kesehatan Klinik
UAS Struktur Data (PIF251315) - Kelompok 2 - Python OOP, CLI

## Deskripsi
Aplikasi CLI untuk mengelola pasien, dokter, antrean pasien, riwayat pemeriksaan, dan keterhubungan ruang pelayanan klinik.
Semua struktur data dibuat sendiri. Seluruh data adalah **data simulasi** (100 pasien, 12 dokter, 8 ruang).

## Anggota Kelompok
| Nama | NIM |
|------|-----|
| ...  | ... |

## Pemetaan Struktur Data -> Fitur
| Struktur data | File | Digunakan pada |
|---|---|---|
| Array dinamis | dynamic_array.py | Daftar pasien, dokter, ruang; dasar Stack |
| Linked List | linked_list.py | Riwayat pemeriksaan tiap pasien |
| Stack | stack.py | Riwayat aksi / undo; dipakai DFS |
| Queue | queue_ds.py | Antrean pasien; dipakai BFS |
| BST | bst.py | Cari pasien berdasarkan ID Pasien (+ preorder/inorder/postorder) |
| Hash Table | hash_table.py | Cari dokter berdasarkan ID Dokter (chaining, load factor, resize) |
| Graph | graph.py | Keterhubungan ruang (adjacency list, BFS, DFS) |

## File lain
```
main.py        menu CLI
klinik.py      logika aplikasi (menggabungkan struktur data)
models.py      kelas Pasien, Dokter, Pemeriksaan, Ruang, Aksi
demo.py        demo BST balanced/skewed, collision & resizing, variasi graph
benchmark.py   pengukuran waktu 100 / 1.000 / 10.000 record
```

## Kebutuhan
Python 3.8+ (opsional: `pip install matplotlib` untuk grafik benchmark)

## Cara Menjalankan
```
python main.py        # aplikasi
python benchmark.py   # pengukuran waktu + grafik_kinerja.png
```

## Graph Utama
Tidak berarah dan berbobot (bobot = jarak antar ruang dalam meter), karena pasien/petugas bisa berjalan dua arah.
