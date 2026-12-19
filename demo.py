"""Demo konsep: BST balanced vs skewed, collision & resizing Hash Table, variasi Graph."""
from bst import BST
from hash_table import HashTable
from graph import Graph


def demo_bst():
    print("\n--- BST BALANCED (input: 50,30,70,20,40,60,80) ---")
    seimbang = BST()
    for angka in [50, 30, 70, 20, 40, 60, 80]:
        seimbang.insert(f"P{angka:03d}", angka)
    seimbang.tampil_bentuk(batas_level=10)
    print(f"   Tinggi = {seimbang.tinggi()}, balanced = {seimbang.is_balanced()}")

    print("\n--- BST SKEWED (input terurut: 10,20,...,70) ---")
    miring = BST()
    for angka in [10, 20, 30, 40, 50, 60, 70]:
        miring.insert(f"P{angka:03d}", angka)
    miring.tampil_bentuk(batas_level=10)
    print(f"   Tinggi = {miring.tinggi()}, balanced = {miring.is_balanced()}")
    print("   Dampak: skewed -> search O(n); balanced -> search O(log n).")


def demo_hash():
    print("\n--- DEMO HASH TABLE (kapasitas awal 5, chaining, resize jika LF > 0.75) ---")
    tabel = HashTable(kapasitas=5)
    # D01 dan D06 sama-sama masuk indeks 0 pada kapasitas 5 -> collision
    for kunci in ["D01", "D06", "D02", "D07", "D03", "D04"]:
        resize_sebelum = tabel.jumlah_resize
        lf_sebelum = tabel.load_factor()
        indeks, collision = tabel.insert(kunci, "dokter " + kunci)
        print(f"   insert {kunci}: indeks {indeks}{'  [COLLISION]' if collision else ''}"
              f" | n={tabel.jumlah}, LF sebelum={lf_sebelum:.2f}, LF sesudah={tabel.load_factor():.2f}")
        if tabel.jumlah_resize > resize_sebelum:
            print(f"      >>> RESIZE: kapasitas jadi {tabel.kapasitas}, semua kunci di-hash ulang")
    print("\n   Isi tabel akhir:")
    tabel.tampil_tabel()
    print(f"   Total collision: {tabel.jumlah_collision}")


def demo_graph():
    print("\n--- VARIASI GRAPH (4 simpul R01-R04) ---")
    for berarah, berbobot in [(False, False), (False, True), (True, False), (True, True)]:
        g = Graph(berarah, berbobot)
        g.tambah_edge("R01", "R02", 10)
        g.tambah_edge("R02", "R03", 15)
        g.tambah_edge("R02", "R04", 20)
        g.tambah_edge("R03", "R04", 5)
        print(f"\n   Graph: {g.jenis()}")
        g.tampil_adjacency()
        print(f"   BFS dari R01: {' -> '.join(g.bfs('R01'))}")
        print(f"   DFS dari R01: {' -> '.join(g.dfs('R01'))}")
    print("\n   Tidak berarah: edge A-B disimpan di daftar A dan daftar B."
          "\n   Berarah: edge hanya disimpan di daftar asal."
          "\n   Berbobot: setiap tetangga disimpan bersama bobotnya.")
