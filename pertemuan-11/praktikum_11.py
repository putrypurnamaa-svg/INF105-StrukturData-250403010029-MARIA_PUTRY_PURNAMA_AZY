
from custom_queue import LinkedQueue


# ==================================================
# TUGAS 1: GRAPH MATRIX
# ==================================================

class GraphMatrix:
    def __init__(self, num_vertices, directed=False):
        self.num_vertices = num_vertices
        self.directed = directed

        self.matrix = [
            [0 for _ in range(num_vertices)]
            for _ in range(num_vertices)
        ]

    def _validate_vertex(self, v):
        if not 0 <= v < self.num_vertices:
            raise IndexError(
                f"Indeks simpul {v} di luar jangkauan "
                f"(0..{self.num_vertices - 1})!"
            )

    def add_edge(self, u, v, weight=1):
        self._validate_vertex(u)
        self._validate_vertex(v)

        self.matrix[u][v] = weight

        if not self.directed:
            self.matrix[v][u] = weight

    def remove_edge(self, u, v):
        self._validate_vertex(u)
        self._validate_vertex(v)

        self.matrix[u][v] = 0

        if not self.directed:
            self.matrix[v][u] = 0

    def is_adjacent(self, u, v):
        self._validate_vertex(u)
        self._validate_vertex(v)

        return self.matrix[u][v] != 0

    def display(self):
        for row in self.matrix:
            print(" ".join(f"{val:2d}" for val in row))


# ==================================================
# TUGAS 2 DAN 3: GRAPH LIST
# ==================================================

class GraphList:
    def __init__(self, directed=False):
        self.adj_list = {}
        self.directed = directed

    def add_vertex(self, vertex):
        if vertex not in self.adj_list:
            self.adj_list[vertex] = []

    def add_edge(self, u, v):
        self.add_vertex(u)
        self.add_vertex(v)

        if v not in self.adj_list[u]:
            self.adj_list[u].append(v)

        if not self.directed and u not in self.adj_list[v]:
            self.adj_list[v].append(u)

    # ----------------------------------------------
    # TUGAS 2: BREADTH-FIRST SEARCH (BFS)
    # ----------------------------------------------

    def bfs(self, start_vertex):
        if start_vertex not in self.adj_list:
            raise ValueError(
                f"Simpul awal '{start_vertex}' tidak ditemukan!"
            )

        visited = set()
        queue = LinkedQueue()
        result = []

        visited.add(start_vertex)
        queue.enqueue(start_vertex)

        while not queue.is_empty():
            current = queue.dequeue()
            result.append(current)

            for neighbor in self.adj_list[current]:
                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.enqueue(neighbor)

        return result

    # ----------------------------------------------
    # TUGAS 2: DEPTH-FIRST SEARCH (DFS)
    # ----------------------------------------------

    def dfs(self, start_vertex):
        if start_vertex not in self.adj_list:
            raise ValueError(
                f"Simpul awal '{start_vertex}' tidak ditemukan!"
            )

        visited = set()
        result = []

        self._dfs_recursive(start_vertex, visited, result)

        return result

    def _dfs_recursive(self, current, visited, result):
        visited.add(current)
        result.append(current)

        for neighbor in self.adj_list[current]:
            if neighbor not in visited:
                self._dfs_recursive(neighbor, visited, result)

    # ----------------------------------------------
    # TUGAS 3: CYCLE DETECTION
    # ----------------------------------------------

    def has_cycle_undirected(self):
        """Mendeteksi siklus pada graf tak berarah menggunakan DFS."""

        visited = set()

        def _dfs_cycle(current, parent):
            visited.add(current)

            for neighbor in self.adj_list[current]:
                if neighbor not in visited:
                    if _dfs_cycle(neighbor, current):
                        return True

                elif neighbor != parent:
                    return True

            return False

        # Memeriksa semua simpul, termasuk komponen terpisah
        for vertex in self.adj_list:
            if vertex not in visited:
                if _dfs_cycle(vertex, None):
                    return True

        return False

    # ----------------------------------------------
    # TUGAS 3: SHORTEST PATH BFS
    # ----------------------------------------------

    def shortest_path_bfs(self, start, goal):
        """Mencari jalur terpendek berdasarkan jumlah hop menggunakan BFS."""

        if start not in self.adj_list or goal not in self.adj_list:
            return None

        visited = {start}
        queue = LinkedQueue()

        # Menyimpan riwayat jalur di dalam antrean
        queue.enqueue([start])

        while not queue.is_empty():
            path = queue.dequeue()
            current = path[-1]

            if current == goal:
                return path

            for neighbor in self.adj_list[current]:
                if neighbor not in visited:
                    visited.add(neighbor)

                    new_path = list(path)
                    new_path.append(neighbor)

                    queue.enqueue(new_path)

        return None


# ==================================================
# PROGRAM UTAMA
# ==================================================

if __name__ == "__main__":

    # ==============================================
    # PENGUJIAN TUGAS 1: GRAPH MATRIX
    # ==============================================

    print("======================================")
    print("       TUGAS 1: GRAPH MATRIX")
    print("======================================")

    graph_matrix = GraphMatrix(5, directed=False)

    edges_matrix = [
        (0, 1),
        (0, 2),
        (1, 3),
        (2, 3),
        (3, 4)
    ]

    for u, v in edges_matrix:
        graph_matrix.add_edge(u, v)

    print("\nAdjacency Matrix:")
    graph_matrix.display()

    print("\nPengujian Koneksi:")
    print("Simpul 0 dan 1:", graph_matrix.is_adjacent(0, 1))
    print("Simpul 0 dan 4:", graph_matrix.is_adjacent(0, 4))


    # ==============================================
    # MEMBUAT GRAF KOTA JAWA TIMUR
    # ==============================================

    graph_list = GraphList(directed=False)

    edges_list = [
        ("Malang", "Surabaya"),
        ("Malang", "Blitar"),
        ("Surabaya", "Gresik"),
        ("Surabaya", "Mojokerto"),
        ("Blitar", "Kediri"),
        ("Mojokerto", "Kediri")
    ]

    for u, v in edges_list:
        graph_list.add_edge(u, v)


    # ==============================================
    # PENGUJIAN TUGAS 2: GRAPH LIST
    # ==============================================

    print("\n======================================")
    print("        TUGAS 2: GRAPH LIST")
    print("======================================")

    print("\nAdjacency List:")

    for vertex, neighbors in graph_list.adj_list.items():
        print(f"{vertex}: {neighbors}")

    print("\nBFS dari Malang:")
    print(graph_list.bfs("Malang"))

    print("\nDFS dari Malang:")
    print(graph_list.dfs("Malang"))


    # ==============================================
    # PENGUJIAN TUGAS 3: CYCLE DETECTION
    # ==============================================

    print("\n======================================")
    print("       TUGAS 3: CYCLE DETECTION")
    print("======================================")

    print(
        "Apakah graf memiliki siklus?",
        graph_list.has_cycle_undirected()
    )


    # ==============================================
    # PENGUJIAN TUGAS 3: SHORTEST PATH
    # ==============================================

    print("\n======================================")
    print("       TUGAS 3: SHORTEST PATH")
    print("======================================")

    shortest_path = graph_list.shortest_path_bfs(
        "Malang",
        "Kediri"
    )

    print("Jalur terpendek dari Malang ke Kediri:")
    print(shortest_path)

    if shortest_path is not None:
        print("Jumlah hop:", len(shortest_path) - 1)
