"""Binary Search Tree (BST) buatan sendiri. Kunci: ID Pasien.
Aturan: kunci lebih kecil -> kiri, kunci lebih besar -> kanan."""


class NodeBST:
    def __init__(self, kunci, data):
        self.kunci = kunci
        self.data = data
        self.kiri = None
        self.kanan = None


class BST:
    def __init__(self):
        self.root = None
        self.ukuran = 0

    def __len__(self):
        return self.ukuran
    
        
    # ---------- insert ----------
    def insert(self, kunci, data):
        """Rata-rata O(log n), terburuk O(n) (pohon skewed). False jika kunci sudah ada."""
        if self.search(kunci) is not None:
            return False
        self.root = self._insert(self.root, kunci, data)
        self.ukuran += 1
        return True

    def _insert(self, node, kunci, data):
        if node is None:
            return NodeBST(kunci, data)
        if kunci < node.kunci:
            node.kiri = self._insert(node.kiri, kunci, data)
        else:
            node.kanan = self._insert(node.kanan, kunci, data)
        return node

    # ---------- search ----------
    def search(self, kunci):
        """Rata-rata O(log n), terburuk O(n). Mengembalikan data atau None."""
        node = self.root
        while node is not None:
            if kunci == node.kunci:
                return node.data
            if kunci < node.kunci:
                node = node.kiri
            else:
                node = node.kanan
        return None

    # ---------- delete ----------
    def delete(self, kunci):
        if self.search(kunci) is None:
            return False
        self.root = self._delete(self.root, kunci)
        self.ukuran -= 1
        return True

    def _delete(self, node, kunci):
        if kunci < node.kunci:
            node.kiri = self._delete(node.kiri, kunci)
        elif kunci > node.kunci:
            node.kanan = self._delete(node.kanan, kunci)
        else:
            if node.kiri is None:            # 0 anak atau 1 anak (kanan)
                return node.kanan
            if node.kanan is None:           # 1 anak (kiri)
                return node.kiri
            # 2 anak: ganti dengan nilai terkecil di subtree kanan (suksesor inorder)
            suksesor = node.kanan
            while suksesor.kiri is not None:
                suksesor = suksesor.kiri
            node.kunci = suksesor.kunci
            node.data = suksesor.data
            node.kanan = self._delete(node.kanan, suksesor.kunci)
        return node

    # ---------- traversal (hasil: list kunci) ----------
    def preorder(self):
        hasil = []
        self._preorder(self.root, hasil)
        return hasil

    def _preorder(self, node, hasil):
        if node is not None:
            hasil.append(node.kunci)             # Root
            self._preorder(node.kiri, hasil)     # Kiri
            self._preorder(node.kanan, hasil)    # Kanan

    def inorder(self):
        hasil = []
        self._inorder(self.root, hasil)
        return hasil

    def _inorder(self, node, hasil):
        if node is not None:
            self._inorder(node.kiri, hasil)      # Kiri
            hasil.append(node.kunci)             # Root
            self._inorder(node.kanan, hasil)     # Kanan

    def postorder(self):
        hasil = []
        self._postorder(self.root, hasil)
        return hasil

    def _postorder(self, node, hasil):
        if node is not None:
            self._postorder(node.kiri, hasil)    # Kiri
            self._postorder(node.kanan, hasil)   # Kanan
            hasil.append(node.kunci)             # Root

    # ---------- bentuk pohon ----------
    def tinggi(self):
        return self._tinggi(self.root)

    def _tinggi(self, node):
        if node is None:
            return 0
        kiri = self._tinggi(node.kiri)
        kanan = self._tinggi(node.kanan)
        return 1 + max(kiri, kanan)

    def is_balanced(self):
        """Balanced jika selisih tinggi kiri-kanan setiap node <= 1."""
        return self._seimbang(self.root)

    def _seimbang(self, node):
        if node is None:
            return True
        selisih = abs(self._tinggi(node.kiri) - self._tinggi(node.kanan))
        return selisih <= 1 and self._seimbang(node.kiri) and self._seimbang(node.kanan)

    def tampil_bentuk(self, batas_level=4):
        """Cetak pohon menyamping: akar di kiri, anak kanan di atas, anak kiri di bawah."""
        if self.root is None:
            print("   (pohon kosong)")
            return
        self._cetak(self.root, 0, batas_level)

    def _cetak(self, node, level, batas):
        if node is None or level >= batas:
            return
        self._cetak(node.kanan, level + 1, batas)
        print("   " + "      " * level + node.kunci)
        self._cetak(node.kiri, level + 1, batas)
