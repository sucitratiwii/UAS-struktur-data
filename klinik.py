"""Logika aplikasi: SistemKlinik menggabungkan semua struktur data.

  DynamicArray : daftar pasien, dokter, ruang
  Linked List  : riwayat pemeriksaan tiap pasien
  Stack        : riwayat aksi (undo simulasi)
  Queue        : antrean pasien
  BST          : cari pasien berdasarkan ID Pasien
  Hash Table   : cari dokter berdasarkan ID Dokter
  Graph        : keterhubungan ruang pelayanan (BFS/DFS)
"""
import random
from datetime import date

from dynamic_array import DynamicArray
from stack import Stack
from queue_ds import Queue
from bst import BST
from hash_table import HashTable
from graph import Graph
from models import Pasien, Dokter, Pemeriksaan, Ruang, Aksi


class SistemKlinik:
    def __init__(self):
        self.daftar_pasien = DynamicArray()
        self.daftar_dokter = DynamicArray()
        self.daftar_ruang = DynamicArray()
        self.bst_pasien = BST()
        self.hash_dokter = HashTable()
        self.antrean = Queue()
        self.riwayat_aksi = Stack()
        self.graph_ruang = Graph(berarah=False, berbobot=True)
        self.no_pasien = 1
        self.no_dokter = 1
        self.no_periksa = 1

    # ---------------------------------------------------------- PASIEN
    def tambah_pasien(self, nama, umur, alamat, kontak, catat_aksi=True):
        id_baru = f"P{self.no_pasien:03d}"
        self.no_pasien += 1
        pasien = Pasien(id_baru, nama, umur, alamat, kontak)
        self.daftar_pasien.append(pasien)              # Array
        self.bst_pasien.insert(id_baru, pasien)        # BST
        if catat_aksi:
            self.riwayat_aksi.push(Aksi("TAMBAH_PASIEN", pasien))   # Stack
        return pasien

    def cari_pasien(self, id_pasien):
        return self.bst_pasien.search(id_pasien)       # BST

    def cari_pasien_nama(self, kata):
        hasil = []
        for pasien in self.daftar_pasien:              # pencarian linear di Array
            if kata.lower() in pasien.nama.lower():
                hasil.append(pasien)
        return hasil

    def ubah_pasien(self, id_pasien, nama, umur, alamat, kontak):
        pasien = self.cari_pasien(id_pasien)
        if pasien is None:
            return False
        if nama:
            pasien.nama = nama
        if umur:
            pasien.umur = umur
        if alamat:
            pasien.alamat = alamat
        if kontak:
            pasien.kontak = kontak
        return True

    def hapus_pasien(self, id_pasien):
        """Mengembalikan (berhasil, pesan)."""
        if self.cari_pasien(id_pasien) is None:
            return False, "Pasien tidak ditemukan."
        if self.antrean.contains(id_pasien):
            return False, "Pasien masih ada di antrean, tidak dapat dihapus."
        self.daftar_pasien.remove_at(self.daftar_pasien.cari("id_pasien", id_pasien))
        self.bst_pasien.delete(id_pasien)
        return True, "Pasien berhasil dihapus."

    # ---------------------------------------------------------- DOKTER
    def tambah_dokter(self, nama, spesialisasi):
        dokter = Dokter(f"D{self.no_dokter:02d}", nama, spesialisasi)
        self.no_dokter += 1
        self.daftar_dokter.append(dokter)                    # Array
        self.hash_dokter.insert(dokter.id_dokter, dokter)    # Hash Table
        return dokter

    def cari_dokter(self, id_dokter):
        return self.hash_dokter.search(id_dokter)            # Hash Table

    def hapus_dokter(self, id_dokter):
        if self.cari_dokter(id_dokter) is None:
            return False
        self.daftar_dokter.remove_at(self.daftar_dokter.cari("id_dokter", id_dokter))
        self.hash_dokter.delete(id_dokter)
        return True

    # ---------------------------------------------------------- ANTREAN
    def daftar_antrean(self, id_pasien):
        if self.cari_pasien(id_pasien) is None:
            return False, "Pasien tidak ditemukan."
        if self.antrean.contains(id_pasien):
            return False, "Pasien sudah ada di antrean."
        self.antrean.enqueue(id_pasien)                      # Queue
        return True, f"Pasien {id_pasien} masuk antrean nomor {len(self.antrean)}."

    def panggil_pasien(self, id_dokter, keluhan, status):
        """Dequeue pasien terdepan, lalu catat pemeriksaan ke Linked List riwayat."""
        id_pasien = self.antrean.dequeue()                   # Queue
        pasien = self.cari_pasien(id_pasien)
        periksa = Pemeriksaan(f"PK{self.no_periksa:04d}", id_pasien, id_dokter,
                              date.today().isoformat(), keluhan, status)
        self.no_periksa += 1
        pasien.riwayat.insert_last(periksa)                  # Linked List
        self.riwayat_aksi.push(Aksi("PERIKSA", pasien, periksa))   # Stack
        return periksa

    # ---------------------------------------------------------- UNDO
    def undo(self):
        """Pop aksi teratas dari Stack lalu batalkan (simulasi)."""
        if self.riwayat_aksi.is_empty():
            return "Tidak ada aksi yang dapat dibatalkan."
        aksi = self.riwayat_aksi.pop()
        if aksi.jenis == "TAMBAH_PASIEN":
            berhasil, pesan = self.hapus_pasien(aksi.pasien.id_pasien)
            if not berhasil:
                self.riwayat_aksi.push(aksi)     # gagal -> kembalikan ke stack
                return "Gagal membatalkan: " + pesan
            return f"Undo: penambahan pasien {aksi.pasien.id_pasien} dibatalkan."
        aksi.pasien.riwayat.delete("id_pemeriksaan", aksi.pemeriksaan.id_pemeriksaan)
        return f"Undo: pemeriksaan {aksi.pemeriksaan.id_pemeriksaan} dibatalkan."

    # ---------------------------------------------------------- RUANG (Graph)
    def nama_ruang(self):
        """Kamus id ruang -> nama ruang (untuk tampilan)."""
        kamus = {}
        for r in self.daftar_ruang:
            kamus[r.id_ruang] = r.nama
        return kamus

    def _bangun_ruang(self):
        ruang = [("R01", "Pendaftaran"), ("R02", "Ruang Tunggu"), ("R03", "Poli Umum"),
                 ("R04", "Poli Gigi"), ("R05", "Poli Anak"), ("R06", "Laboratorium"),
                 ("R07", "Apotek"), ("R08", "Kasir")]
        for id_ruang, nama in ruang:
            self.daftar_ruang.append(Ruang(id_ruang, nama))
            self.graph_ruang.tambah_simpul(id_ruang)
        # (ruang A, ruang B, jarak dalam meter)
        koneksi = [("R01", "R02", 10), ("R02", "R03", 15), ("R02", "R04", 20),
                   ("R02", "R05", 20), ("R03", "R06", 25), ("R03", "R07", 30),
                   ("R04", "R07", 35), ("R05", "R07", 30), ("R07", "R08", 10)]
        for a, b, jarak in koneksi:
            self.graph_ruang.tambah_edge(a, b, jarak)

    # ---------------------------------------------------------- DATA SIMULASI
    def muat_data_simulasi(self):
        """Isi 100 pasien, 12 dokter, 8 ruang (semua data simulasi)."""
        self.__init__()
        random.seed(7)
        depan = ["Andi", "Budi", "Citra", "Dewi", "Eka", "Fajar", "Gita", "Hadi",
                 "Indah", "Joko", "Kiki", "Lina", "Maya", "Nanda", "Putri", "Rina"]
        belakang = ["Pratama", "Saputra", "Lestari", "Wijaya", "Hidayat", "Rahma",
                    "Nugraha", "Utami", "Siregar", "Ramadhan"]
        spesialis = ["Umum", "Gigi", "Anak", "Penyakit Dalam", "THT", "Mata",
                     "Kulit", "Saraf", "Gizi", "Bedah", "Jantung", "Paru"]
        keluhan = ["Demam", "Batuk pilek", "Sakit kepala", "Nyeri gigi", "Sakit perut"]

        for i in range(12):
            nama = "dr. " + random.choice(depan) + " " + random.choice(belakang)
            self.tambah_dokter(nama, spesialis[i])

        # Array diisi urut ID, BST diisi urutan acak supaya pohon tidak skewed
        semua = []
        for i in range(100):
            nama = random.choice(depan) + " " + random.choice(belakang)
            pasien = Pasien(f"P{self.no_pasien:03d}", nama, random.randint(1, 80),
                            f"Jl. Simulasi No. {random.randint(1, 99)}", f"0800-0000-{i + 1:04d}")
            self.no_pasien += 1
            self.daftar_pasien.append(pasien)
            semua.append(pasien)
        acak = list(semua)
        random.shuffle(acak)
        for pasien in acak:
            self.bst_pasien.insert(pasien.id_pasien, pasien)

        for pasien in acak[:30]:             # riwayat awal untuk 30 pasien
            dokter = f"D{random.randint(1, 12):02d}"
            pasien.riwayat.insert_last(Pemeriksaan(
                f"PK{self.no_periksa:04d}", pasien.id_pasien, dokter,
                f"2026-{random.randint(1, 11):02d}-{random.randint(1, 28):02d}",
                random.choice(keluhan), "Selesai"))
            self.no_periksa += 1

        for pasien in acak[30:33]:           # antrean awal 3 pasien
            self.antrean.enqueue(pasien.id_pasien)
        self._bangun_ruang()
        
