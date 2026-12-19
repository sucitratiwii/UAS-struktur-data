"""Queue (FIFO) buatan sendiri, memakai node berantai (front dan rear)."""
from linked_list import Node


class Queue:
    def __init__(self):
        self.front_node = None
        self.rear_node = None
        self.ukuran = 0

    def __len__(self):
        return self.ukuran

    def __iter__(self):
        sekarang = self.front_node
        while sekarang is not None:
            yield sekarang.data
            sekarang = sekarang.next

    def is_empty(self):
        return self.ukuran == 0

    def enqueue(self, nilai):
        """Masuk dari belakang. O(1)."""
        baru = Node(nilai)
        if self.rear_node is None:
            self.front_node = baru
        else:
            self.rear_node.next = baru
        self.rear_node = baru
        self.ukuran += 1

    def dequeue(self):
        """Keluar dari depan. O(1)."""
        if self.is_empty():
            raise IndexError("Queue kosong")
        nilai = self.front_node.data
        self.front_node = self.front_node.next
        if self.front_node is None:
            self.rear_node = None
        self.ukuran -= 1
        return nilai

    def front(self):
        if self.is_empty():
            raise IndexError("Queue kosong")
        return self.front_node.data

    def contains(self, nilai):
        for isi in self:
            if isi == nilai:
                return True
        return False

    def display(self):
        if self.is_empty():
            print("   (antrean kosong)")
        nomor = 1
        for isi in self:
            tanda = "   <-- FRONT (dipanggil berikutnya)" if nomor == 1 else ""
            print(f"   {nomor}. {isi}{tanda}")
            nomor += 1
