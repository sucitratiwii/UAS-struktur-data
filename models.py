"""Kelas data (entitas) klinik."""
from linked_list import LinkedList


class Pasien:
    def __init__(self, id_pasien, nama, umur, alamat, kontak):
        self.id_pasien = id_pasien
        self.nama = nama
        self.umur = umur
        self.alamat = alamat
        self.kontak = kontak
        self.riwayat = LinkedList()          # riwayat pemeriksaan (Linked List)

    def __str__(self):
        return f"{self.id_pasien} | {self.nama:<20} | {self.umur} th | {self.alamat} | {self.kontak}"


class Dokter:
    def __init__(self, id_dokter, nama, spesialisasi):
        self.id_dokter = id_dokter
        self.nama = nama
        self.spesialisasi = spesialisasi

    def __str__(self):
        return f"{self.id_dokter} | {self.nama:<24} | {self.spesialisasi}"


class Pemeriksaan:
    def __init__(self, id_pemeriksaan, id_pasien, id_dokter, tanggal, keluhan, status):
        self.id_pemeriksaan = id_pemeriksaan
        self.id_pasien = id_pasien
        self.id_dokter = id_dokter
        self.tanggal = tanggal
        self.keluhan = keluhan
        self.status = status

    def __str__(self):
        return (f"{self.id_pemeriksaan} | {self.tanggal} | Dokter {self.id_dokter} | "
                f"{self.keluhan} | {self.status}")


class Ruang:
    def __init__(self, id_ruang, nama):
        self.id_ruang = id_ruang
        self.nama = nama


class Aksi:
    """Catatan satu aksi, disimpan di Stack untuk fitur undo."""
    def __init__(self, jenis, pasien, pemeriksaan=None):
        self.jenis = jenis                   # "TAMBAH_PASIEN" atau "PERIKSA"
        self.pasien = pasien
        self.pemeriksaan = pemeriksaan

    def __str__(self):
        if self.jenis == "PERIKSA":
            return f"PERIKSA {self.pemeriksaan.id_pemeriksaan} (pasien {self.pasien.id_pasien})"
        return f"TAMBAH_PASIEN {self.pasien.id_pasien} ({self.pasien.nama})"
