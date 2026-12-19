"""Graph dengan adjacency list. Bisa berarah/tidak berarah dan berbobot/tidak berbobot.
BFS memakai Queue buatan sendiri, DFS memakai Stack buatan sendiri."""
from queue_ds import Queue
from stack import Stack


class Graph:
    def __init__(self, berarah=False, berbobot=False):
        self.berarah = berarah
        self.berbobot = berbobot
        self.adj = {}        # simpul -> daftar pasangan (tetangga, bobot)

    def jenis(self):
        arah = "Berarah" if self.berarah else "Tidak berarah"
        bobot = "berbobot" if self.berbobot else "tidak berbobot"
        return arah + ", " + bobot

    def tambah_simpul(self, simpul):
        if simpul not in self.adj:
            self.adj[simpul] = []

    def tambah_edge(self, asal, tujuan, bobot=1):
        self.tambah_simpul(asal)
        self.tambah_simpul(tujuan)
        self.adj[asal].append((tujuan, bobot))
        if not self.berarah:                       # tidak berarah: simpan dua arah
            self.adj[tujuan].append((asal, bobot))

    def tampil_adjacency(self, nama=None):
        for simpul in self.adj:
            label = simpul
            if nama is not None:
                label = f"{simpul} ({nama[simpul]})"
            tetangga = []
            for t, b in self.adj[simpul]:
                tetangga.append(f"{t}[{b}]" if self.berbobot else t)
            print(f"   {label} -> {', '.join(tetangga)}")

    def bfs(self, awal):
        """Breadth-First Search (pakai Queue). O(V + E)."""
        if awal not in self.adj:
            return []
        dikunjungi = [awal]
        antrean = Queue()
        antrean.enqueue(awal)
        hasil = []
        while not antrean.is_empty():
            sekarang = antrean.dequeue()
            hasil.append(sekarang)
            for tetangga, _ in self.adj[sekarang]:
                if tetangga not in dikunjungi:
                    dikunjungi.append(tetangga)
                    antrean.enqueue(tetangga)
        return hasil

    def dfs(self, awal):
        """Depth-First Search (pakai Stack). O(V + E)."""
        if awal not in self.adj:
            return []
        dikunjungi = []
        tumpukan = Stack()
        tumpukan.push(awal)
        while not tumpukan.is_empty():
            sekarang = tumpukan.pop()
            if sekarang in dikunjungi:
                continue
            dikunjungi.append(sekarang)
            # tetangga dimasukkan terbalik agar tetangga pertama diproses lebih dulu
            for i in range(len(self.adj[sekarang]) - 1, -1, -1):
                tetangga = self.adj[sekarang][i][0]
                if tetangga not in dikunjungi:
                    tumpukan.push(tetangga)
        return dikunjungi
