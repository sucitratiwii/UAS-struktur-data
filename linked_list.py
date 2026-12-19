"""Singly Linked List buatan sendiri (pointer head dan tail)."""


class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None
        self.tail = None
        self.ukuran = 0

    def __len__(self):
        return self.ukuran

    def __iter__(self):
        """Traversal dari head sampai akhir. O(n)."""
        sekarang = self.head
        while sekarang is not None:
            yield sekarang.data
            sekarang = sekarang.next

    def insert_last(self, data):
        """Sisip di belakang. O(1) karena ada pointer tail."""
        baru = Node(data)
        if self.head is None:
            self.head = baru
        else:
            self.tail.next = baru
        self.tail = baru
        self.ukuran += 1

    def search(self, atribut, nilai):
        """Cari data berdasarkan atribut. O(n). Mengembalikan data atau None."""
        sekarang = self.head
        while sekarang is not None:
            if getattr(sekarang.data, atribut) == nilai:
                return sekarang.data
            sekarang = sekarang.next
        return None

    def delete(self, atribut, nilai):
        """Hapus node pertama yang cocok. O(n). Mengembalikan True/False."""
        sebelum = None
        sekarang = self.head
        while sekarang is not None:
            if getattr(sekarang.data, atribut) == nilai:
                if sebelum is None:
                    self.head = sekarang.next
                else:
                    sebelum.next = sekarang.next
                if sekarang is self.tail:
                    self.tail = sebelum
                self.ukuran -= 1
                return True
            sebelum = sekarang
            sekarang = sekarang.next
        return False

    def display(self):
        if self.head is None:
            print("   (kosong)")
        nomor = 1
        for data in self:
            print(f"   {nomor}. {data}")
            nomor += 1
