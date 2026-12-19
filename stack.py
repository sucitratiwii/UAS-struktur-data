"""Stack (LIFO) buatan sendiri, memakai DynamicArray. Ujung array = TOP."""
from dynamic_array import DynamicArray


class Stack:
    def __init__(self):
        self.isi = DynamicArray()

    def __len__(self):
        return len(self.isi)

    def is_empty(self):
        return len(self.isi) == 0

    def push(self, nilai):
        self.isi.append(nilai)

    def pop(self):
        if self.is_empty():
            raise IndexError("Stack kosong")
        return self.isi.remove_at(len(self.isi) - 1)

    def peek(self):
        if self.is_empty():
            raise IndexError("Stack kosong")
        return self.isi.get(len(self.isi) - 1)

    def display(self):
        """Tampilkan dari TOP ke bawah."""
        if self.is_empty():
            print("   (stack kosong)")
        for i in range(len(self.isi) - 1, -1, -1):
            tanda = "   <-- TOP" if i == len(self.isi) - 1 else ""
            print(f"   [{i + 1}] {self.isi.get(i)}{tanda}")
