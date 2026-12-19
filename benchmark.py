"""Pengukuran waktu insert, search, delete pada 100, 1.000, dan 10.000 record."""
import random
import time

from dynamic_array import DynamicArray
from linked_list import LinkedList
from bst import BST
from hash_table import HashTable
from models import Pasien

UKURAN = [100, 1000, 10000]
JUMLAH_UJI = 100     # Search/Delete: total waktu 100 operasi
STRUKTUR = ["Array", "Linked List", "BST", "Hash Table"]


def waktu(fungsi):
    mulai = time.perf_counter()
    fungsi()
    return time.perf_counter() - mulai


def ukur(nama, data, kunci_uji):
    """Mengembalikan (waktu_insert, waktu_search, waktu_delete) dalam detik."""
    if nama == "Array":
        s = DynamicArray()
        def ins():
            for p in data: s.append(p)
        def cari():
            for k in kunci_uji: s.cari("id_pasien", k)
        def hapus():
            for k in kunci_uji: s.remove_at(s.cari("id_pasien", k))
    elif nama == "Linked List":
        s = LinkedList()
        def ins():
            for p in data: s.insert_last(p)
        def cari():
            for k in kunci_uji: s.search("id_pasien", k)
        def hapus():
            for k in kunci_uji: s.delete("id_pasien", k)
    elif nama == "BST":
        s = BST()
        def ins():
            for p in data: s.insert(p.id_pasien, p)
        def cari():
            for k in kunci_uji: s.search(k)
        def hapus():
            for k in kunci_uji: s.delete(k)
    else:
        s = HashTable()
        def ins():
            for p in data: s.insert(p.id_pasien, p)
        def cari():
            for k in kunci_uji: s.search(k)
        def hapus():
            for k in kunci_uji: s.delete(k)
    return waktu(ins), waktu(cari), waktu(hapus)


def jalankan_benchmark(simpan_grafik=True):
    random.seed(1)
    hasil = {}     # (operasi, struktur) -> daftar waktu per ukuran
    for op in ["Insert", "Search", "Delete"]:
        for st in STRUKTUR:
            hasil[(op, st)] = []

    for n in UKURAN:
        data = []
        for i in range(n):
            data.append(Pasien(f"P{i + 1:06d}", "Pasien", 30, "Jl. Simulasi", "0800"))
        random.shuffle(data)                                 # urutan acak (BST tidak skewed)
        kunci_uji = []
        for p in random.sample(data, JUMLAH_UJI):
            kunci_uji.append(p.id_pasien)
        for st in STRUKTUR:
            t_ins, t_cari, t_hapus = ukur(st, data, kunci_uji)
            hasil[("Insert", st)].append(t_ins)
            hasil[("Search", st)].append(t_cari)
            hasil[("Delete", st)].append(t_hapus)

    print("\nPENGUKURAN WAKTU EKSEKUSI (detik)")
    print(f"Insert = memasukkan n data; Search/Delete = total {JUMLAH_UJI} operasi.\n")
    print(f"{'Operasi':<8}{'Struktur':<13}" + "".join(f"{n:>12,}" for n in UKURAN))
    for op in ["Insert", "Search", "Delete"]:
        for st in STRUKTUR:
            print(f"{op:<8}{st:<13}" + "".join(f"{t:>12.6f}" for t in hasil[(op, st)]))
        print()

    if simpan_grafik:
        try:
            import matplotlib
            matplotlib.use("Agg")
            import matplotlib.pyplot as plt
            fig, sumbu = plt.subplots(1, 3, figsize=(15, 4))
            for ax, op in zip(sumbu, ["Insert", "Search", "Delete"]):
                for st in STRUKTUR:
                    ax.plot(UKURAN, hasil[(op, st)], marker="o", label=st)
                ax.set_title(op)
                ax.set_xlabel("Jumlah data")
                ax.set_ylabel("Waktu (detik)")
                ax.set_xscale("log")
                ax.set_yscale("log")
                ax.legend()
            plt.tight_layout()
            plt.savefig("grafik_kinerja.png", dpi=120)
            print("Grafik disimpan: grafik_kinerja.png")
        except ImportError:
            print("matplotlib belum terpasang, grafik dilewati (pip install matplotlib).")


if __name__ == "__main__":
    jalankan_benchmark()
    
