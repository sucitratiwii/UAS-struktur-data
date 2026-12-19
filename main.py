"""Aplikasi CLI Sistem Manajemen Pelayanan Kesehatan Klinik (UAS Struktur Data - Kelompok 2)."""
import os
import pickle
import sys

from klinik import SistemKlinik
import demo
import benchmark

sys.setrecursionlimit(10000)  # jaga-jaga untuk struktur bersarang (BST/linked list)

# Simpan di folder yang sama dengan main.py, apa pun folder kerja terminalnya
FILE_DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data_klinik.pkl")


def simpan(sistem):
    """Simpan seluruh objek SistemKlinik ke file (tulis ke file sementara dulu agar aman)."""
    sementara = FILE_DATA + ".tmp"
    with open(sementara, "wb") as f:
        pickle.dump(sistem, f)
    os.replace(sementara, FILE_DATA)


def muat():
    """Kembalikan objek SistemKlinik dari file, atau None kalau belum ada/rusak."""
    if not os.path.exists(FILE_DATA):
        return None
    try:
        with open(FILE_DATA, "rb") as f:
            return pickle.load(f)
    except Exception as e:
        print(f"   ! Gagal memuat data tersimpan ({e}). Memakai data simulasi.")
        return None


# ------------------------------------------------------------ helper input
def input_teks(pesan):
    while True:
        isi = input(pesan).strip()
        if isi != "":
            return isi
        print("   ! Input tidak boleh kosong.")


def input_angka(pesan, minimal, maksimal):
    while True:
        isi = input(pesan).strip()
        if isi.isdigit() and minimal <= int(isi) <= maksimal:
            return int(isi)
        print(f"   ! Masukkan angka {minimal}-{maksimal}.")


def judul(teks):
    print("\n" + "=" * 60)
    print("  " + teks)
    print("=" * 60)


def tampil_id(daftar, batas=20):
    teks = ", ".join(daftar[:batas])
    if len(daftar) > batas:
        teks += f", ... (total {len(daftar)} node)"
    print("   " + teks)


# ------------------------------------------------------------ sub-menu
def menu_pasien(s):
    while True:
        judul("DATA PASIEN (Array + BST)")
        print("1. Tambah pasien\n2. Tampilkan pasien (Array)\n3. Cari pasien by ID (BST)")
        print("4. Cari pasien by nama (linear)\n5. Ubah pasien\n6. Hapus pasien\n0. Kembali")
        pilih = input_angka("Pilih: ", 0, 6)
        if pilih == 0:
            return
        if pilih == 1:
            nama = input_teks("Nama   : ")
            umur = input_angka("Umur   : ", 0, 120)
            alamat = input_teks("Alamat : ")
            kontak = input_teks("Kontak : ")
            p = s.tambah_pasien(nama, umur, alamat, kontak)
            print(f"   Pasien ditambahkan, ID = {p.id_pasien}")
        elif pilih == 2:
            total = len(s.daftar_pasien)
            if total == 0:
                print("   Belum ada pasien.")
                continue
            jumlah = input_angka(f"Tampilkan berapa data (1-{total}): ", 1, total)
            for i in range(jumlah):
                print("   " + str(s.daftar_pasien.get(i)))
            print(f"   Total: {total} | kapasitas array: {s.daftar_pasien.kapasitas}")
        elif pilih == 3:
            p = s.cari_pasien(input_teks("ID Pasien (contoh P010): ").upper())
            print("   " + str(p) if p else "   Pasien tidak ditemukan.")
        elif pilih == 4:
            hasil = s.cari_pasien_nama(input_teks("Kata kunci nama: "))
            for p in hasil[:10]:
                print("   " + str(p))
            print(f"   Ditemukan {len(hasil)} pasien.")
        elif pilih == 5:
            id_p = input_teks("ID Pasien yang diubah: ").upper()
            if s.cari_pasien(id_p) is None:
                print("   Pasien tidak ditemukan.")
                continue
            print("   (kosongkan jika tidak diubah)")
            nama = input("Nama baru   : ").strip()
            umur = input("Umur baru   : ").strip()
            alamat = input("Alamat baru : ").strip()
            kontak = input("Kontak baru : ").strip()
            umur = int(umur) if umur.isdigit() and 0 < int(umur) <= 120 else None
            s.ubah_pasien(id_p, nama, umur, alamat, kontak)
            print("   Data diperbarui: " + str(s.cari_pasien(id_p)))
        elif pilih == 6:
            berhasil, pesan = s.hapus_pasien(input_teks("ID Pasien yang dihapus: ").upper())
            print("   " + pesan)


def menu_dokter(s):
    while True:
        judul("DATA DOKTER (Array + Hash Table)")
        print("1. Tambah dokter\n2. Tampilkan dokter\n3. Cari dokter by ID (Hash Table)")
        print("4. Hapus dokter\n5. Lihat isi Hash Table & load factor\n6. Demo collision & resizing\n0. Kembali")
        pilih = input_angka("Pilih: ", 0, 6)
        if pilih == 0:
            return
        if pilih == 1:
            nama = "dr. " + input_teks("Nama dokter  : ")
            d = s.tambah_dokter(nama, input_teks("Spesialisasi : "))
            print(f"   Dokter ditambahkan, ID = {d.id_dokter}")
        elif pilih == 2:
            for d in s.daftar_dokter:
                print("   " + str(d))
        elif pilih == 3:
            d = s.cari_dokter(input_teks("ID Dokter (contoh D01): ").upper())
            print("   " + str(d) if d else "   Dokter tidak ditemukan.")
        elif pilih == 4:
            ok = s.hapus_dokter(input_teks("ID Dokter yang dihapus: ").upper())
            print("   Dokter dihapus." if ok else "   Dokter tidak ditemukan.")
        elif pilih == 5:
            s.hash_dokter.tampil_tabel()
            print(f"   Collision: {s.hash_dokter.jumlah_collision} | Resize: {s.hash_dokter.jumlah_resize}x")
        elif pilih == 6:
            demo.demo_hash()


def menu_antrean(s):
    while True:
        judul("ANTREAN PASIEN (Queue + Linked List)")
        print("1. Daftarkan ke antrean (enqueue)\n2. Lihat antrean\n3. Lihat terdepan (front)")
        print("4. Panggil pasien & catat pemeriksaan (dequeue)\n0. Kembali")
        pilih = input_angka("Pilih: ", 0, 4)
        if pilih == 0:
            return
        if pilih == 1:
            berhasil, pesan = s.daftar_antrean(input_teks("ID Pasien: ").upper())
            print("   " + pesan)
        elif pilih == 2:
            s.antrean.display()
        elif pilih == 3:
            if s.antrean.is_empty():
                print("   Antrean kosong.")
            else:
                print("   Terdepan: " + str(s.cari_pasien(s.antrean.front())))
        elif pilih == 4:
            if s.antrean.is_empty():
                print("   Antrean kosong.")
                continue
            print("   Dipanggil: " + str(s.cari_pasien(s.antrean.front())))
            id_dokter = input_teks("ID Dokter yang memeriksa: ").upper()
            if s.cari_dokter(id_dokter) is None:
                print("   Dokter tidak ditemukan, dibatalkan.")
                continue
            keluhan = input_teks("Keluhan/diagnosis: ")
            print("   Status: 1. Selesai  2. Rujuk  3. Kontrol ulang")
            status = ["Selesai", "Rujuk", "Kontrol ulang"][input_angka("   Pilih: ", 1, 3) - 1]
            periksa = s.panggil_pasien(id_dokter, keluhan, status)
            print(f"   Tercatat: {periksa}")


def menu_riwayat(s):
    while True:
        judul("RIWAYAT PEMERIKSAAN (Linked List)")
        print("1. Lihat riwayat pasien (traversal)\n2. Cari pemeriksaan by ID\n3. Hapus catatan\n0. Kembali")
        pilih = input_angka("Pilih: ", 0, 3)
        if pilih == 0:
            return
        p = s.cari_pasien(input_teks("ID Pasien: ").upper())
        if p is None:
            print("   Pasien tidak ditemukan.")
        elif pilih == 1:
            print(f"   Riwayat {p.nama} ({len(p.riwayat)} catatan):")
            p.riwayat.display()
        elif pilih == 2:
            hasil = p.riwayat.search("id_pemeriksaan", input_teks("ID Pemeriksaan (PK0001): ").upper())
            print("   " + str(hasil) if hasil else "   Catatan tidak ditemukan.")
        elif pilih == 3:
            ok = p.riwayat.delete("id_pemeriksaan", input_teks("ID Pemeriksaan: ").upper())
            print("   Catatan dihapus." if ok else "   Catatan tidak ditemukan.")


def menu_undo(s):
    while True:
        judul("RIWAYAT AKSI / UNDO (Stack)")
        print("1. Lihat riwayat aksi (display)\n2. Lihat aksi teratas (peek)\n3. Batalkan aksi terakhir (pop)\n0. Kembali")
        pilih = input_angka("Pilih: ", 0, 3)
        if pilih == 0:
            return
        if pilih == 1:
            s.riwayat_aksi.display()
        elif pilih == 2:
            print("   " + (str(s.riwayat_aksi.peek()) if not s.riwayat_aksi.is_empty() else "Stack kosong."))
        elif pilih == 3:
            print("   " + s.undo())


def menu_bst(s):
    while True:
        judul("POHON PASIEN (BST by ID Pasien)")
        print("1. Preorder\n2. Inorder\n3. Postorder\n4. Tampilkan bentuk tree\n5. Tinggi & balanced")
        print("6. Demo balanced vs skewed\n0. Kembali")
        pilih = input_angka("Pilih: ", 0, 6)
        if pilih == 0:
            return
        if pilih == 1:
            print("   Preorder (Root-Kiri-Kanan):")
            tampil_id(s.bst_pasien.preorder())
        elif pilih == 2:
            print("   Inorder (Kiri-Root-Kanan, hasil terurut):")
            tampil_id(s.bst_pasien.inorder())
        elif pilih == 3:
            print("   Postorder (Kiri-Kanan-Root):")
            tampil_id(s.bst_pasien.postorder())
        elif pilih == 4:
            s.bst_pasien.tampil_bentuk(batas_level=4)
        elif pilih == 5:
            print(f"   Node = {len(s.bst_pasien)}, tinggi = {s.bst_pasien.tinggi()}, "
                  f"balanced = {s.bst_pasien.is_balanced()}")
        elif pilih == 6:
            demo.demo_bst()


def menu_graph(s):
    nama = s.nama_ruang()
    while True:
        judul("RUANG PELAYANAN (Graph, adjacency list)")
        print("1. Tampilkan adjacency list\n2. BFS\n3. DFS\n4. Demo variasi graph\n0. Kembali")
        pilih = input_angka("Pilih: ", 0, 4)
        if pilih == 0:
            return
        if pilih == 1:
            print(f"   Graph utama: {s.graph_ruang.jenis()} (bobot = jarak meter)")
            s.graph_ruang.tampil_adjacency(nama)
        elif pilih in (2, 3):
            awal = input_teks("Ruang awal (contoh R01): ").upper()
            hasil = s.graph_ruang.bfs(awal) if pilih == 2 else s.graph_ruang.dfs(awal)
            if not hasil:
                print("   Ruang tidak ditemukan.")
            else:
                print("   " + " -> ".join(hasil))
                print("   " + " -> ".join([nama[r] for r in hasil]))
        elif pilih == 4:
            demo.demo_graph()


# ------------------------------------------------------------ menu utama
def main():
    sistem = muat()
    if sistem is None:                      # pertama kali jalan / file rusak
        sistem = SistemKlinik()
        sistem.muat_data_simulasi()
        simpan(sistem)
    while True:
        judul("SISTEM MANAJEMEN PELAYANAN KESEHATAN KLINIK")
        print("1. Data Pasien\n2. Data Dokter\n3. Antrean Pasien\n4. Riwayat Pemeriksaan")
        print("5. Riwayat Aksi / Undo\n6. Pohon Pasien (BST)\n7. Ruang Pelayanan (Graph)")
        print("8. Analisis Kinerja (Benchmark)\n9. Muat ulang data simulasi\n0. Keluar")
        pilih = input_angka("Pilih: ", 0, 9)
        if pilih == 0:
            simpan(sistem)
            print("Data tersimpan. Terima kasih.")
            return
        elif pilih == 1:
            menu_pasien(sistem)
        elif pilih == 2:
            menu_dokter(sistem)
        elif pilih == 3:
            menu_antrean(sistem)
        elif pilih == 4:
            menu_riwayat(sistem)
        elif pilih == 5:
            menu_undo(sistem)
        elif pilih == 6:
            menu_bst(sistem)
        elif pilih == 7:
            menu_graph(sistem)
        elif pilih == 8:
            benchmark.jalankan_benchmark()
        elif pilih == 9:
            sistem = SistemKlinik()          # objek baru supaya data lama tidak menumpuk
            sistem.muat_data_simulasi()
            print("   Data simulasi dimuat ulang (100 pasien, 12 dokter, 8 ruang).")
        simpan(sistem)                       # simpan setiap kembali ke menu utama


if __name__ == "__main__":
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        print("\nProgram dihentikan.")
