"""Hash Table buatan sendiri. Kunci: ID Dokter.

Fungsi hash : total = total * 31 + kode_ASCII(karakter), indeks = total mod kapasitas
Collision   : chaining (satu slot menampung rantai node)
Resize      : kapasitas digandakan jika load factor (n/m) > 0.75
"""
from linked_list import Node


class Entri:
    """Isi satu node dalam rantai: pasangan kunci-nilai."""
    def __init__(self, kunci, nilai):
        self.kunci = kunci
        self.nilai = nilai


class HashTable:
    def __init__(self, kapasitas=5):
        self.kapasitas = kapasitas
        self.jumlah = 0
        self.tabel = [None] * kapasitas      # tiap slot = kepala rantai (Node)
        self.jumlah_collision = 0
        self.jumlah_resize = 0

    def __len__(self):
        return self.jumlah

    def fungsi_hash(self, kunci):
        total = 0
        for karakter in kunci:
            total = total * 31 + ord(karakter)
        return total % self.kapasitas

    def load_factor(self):
        return self.jumlah / self.kapasitas

    def insert(self, kunci, nilai):
        """Rata-rata O(1). Mengembalikan (indeks, terjadi_collision)."""
        indeks = self.fungsi_hash(kunci)
        sekarang = self.tabel[indeks]
        while sekarang is not None:              # kunci sudah ada -> timpa nilainya
            if sekarang.data.kunci == kunci:
                sekarang.data.nilai = nilai
                return indeks, False
            sekarang = sekarang.next

        collision = self.tabel[indeks] is not None
        if collision:
            self.jumlah_collision += 1
        baru = Node(Entri(kunci, nilai))
        baru.next = self.tabel[indeks]           # sisip di depan rantai
        self.tabel[indeks] = baru
        self.jumlah += 1

        if self.load_factor() > 0.75:
            self._resize()
        return indeks, collision

    def search(self, kunci):
        """Rata-rata O(1), terburuk O(n). Mengembalikan nilai atau None."""
        sekarang = self.tabel[self.fungsi_hash(kunci)]
        while sekarang is not None:
            if sekarang.data.kunci == kunci:
                return sekarang.data.nilai
            sekarang = sekarang.next
        return None

    def delete(self, kunci):
        indeks = self.fungsi_hash(kunci)
        sebelum = None
        sekarang = self.tabel[indeks]
        while sekarang is not None:
            if sekarang.data.kunci == kunci:
                if sebelum is None:
                    self.tabel[indeks] = sekarang.next
                else:
                    sebelum.next = sekarang.next
                self.jumlah -= 1
                return True
            sebelum = sekarang
            sekarang = sekarang.next
        return False

    def _resize(self):
        """Gandakan kapasitas lalu hash ulang semua kunci (indeks berubah karena m berubah)."""
        tabel_lama = self.tabel
        self.kapasitas = self.kapasitas * 2
        self.tabel = [None] * self.kapasitas
        for kepala in tabel_lama:
            sekarang = kepala
            while sekarang is not None:
                berikut = sekarang.next
                indeks = self.fungsi_hash(sekarang.data.kunci)
                sekarang.next = self.tabel[indeks]
                self.tabel[indeks] = sekarang
                sekarang = berikut
        self.jumlah_resize += 1

    def tampil_tabel(self):
        print(f"   Kapasitas (m) = {self.kapasitas}, Elemen (n) = {self.jumlah}, "
              f"Load factor = {self.load_factor():.2f}")
        for i in range(self.kapasitas):
            rantai = ""
            sekarang = self.tabel[i]
            while sekarang is not None:
                rantai += sekarang.data.kunci
                if sekarang.next is not None:
                    rantai += " -> "
                sekarang = sekarang.next
            print(f"   [{i:>2}] {rantai if rantai else '(kosong)'}")
