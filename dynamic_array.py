"""Array dinamis buatan sendiri.
Penyimpanan dasar: blok [None] * kapasitas. Jika penuh, kapasitas digandakan."""


class DynamicArray:
    def __init__(self):
        self.kapasitas = 4
        self.ukuran = 0
        self.data = [None] * self.kapasitas

    def __len__(self):
        return self.ukuran

    def __iter__(self):
        for i in range(self.ukuran):
            yield self.data[i]

    def _perbesar(self):
        """Gandakan kapasitas lalu salin isi lama. O(n)."""
        baru = [None] * (self.kapasitas * 2)
        for i in range(self.ukuran):
            baru[i] = self.data[i]
        self.data = baru
        self.kapasitas = self.kapasitas * 2

    def append(self, nilai):
        """Tambah di akhir. Rata-rata O(1)."""
        if self.ukuran == self.kapasitas:
            self._perbesar()
        self.data[self.ukuran] = nilai
        self.ukuran += 1

    def get(self, indeks):
        """Akses berdasarkan indeks. O(1)."""
        if indeks < 0 or indeks >= self.ukuran:
            raise IndexError("Indeks di luar jangkauan")
        return self.data[indeks]

    def set(self, indeks, nilai):
        """Ubah elemen. O(1)."""
        if indeks < 0 or indeks >= self.ukuran:
            raise IndexError("Indeks di luar jangkauan")
        self.data[indeks] = nilai

    def remove_at(self, indeks):
        """Hapus elemen, elemen sesudahnya digeser ke kiri. O(n)."""
        if indeks < 0 or indeks >= self.ukuran:
            raise IndexError("Indeks di luar jangkauan")
        nilai = self.data[indeks]
        for i in range(indeks, self.ukuran - 1):
            self.data[i] = self.data[i + 1]
        self.data[self.ukuran - 1] = None
        self.ukuran -= 1
        return nilai

    def cari(self, atribut, nilai):
        """Pencarian linear. Mengembalikan indeks, atau -1 jika tidak ada. O(n)."""
        for i in range(self.ukuran):
            if getattr(self.data[i], atribut) == nilai:
                return i
        return -1
