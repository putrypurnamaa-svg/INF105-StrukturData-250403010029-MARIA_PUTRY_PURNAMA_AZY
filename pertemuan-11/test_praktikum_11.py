
import unittest

from praktikum_11 import GraphMatrix, GraphList


# ==================================================
# TEST TUGAS 1: GRAPH MATRIX
# ==================================================

class TestGraphMatrix(unittest.TestCase):

    def setUp(self):
        self.graph = GraphMatrix(5, directed=False)

    def test_add_edge(self):
        self.graph.add_edge(0, 1)

        self.assertTrue(self.graph.is_adjacent(0, 1))
        self.assertTrue(self.graph.is_adjacent(1, 0))

    def test_remove_edge(self):
        self.graph.add_edge(0, 1)
        self.graph.remove_edge(0, 1)

        self.assertFalse(self.graph.is_adjacent(0, 1))
        self.assertFalse(self.graph.is_adjacent(1, 0))

    def test_is_adjacent(self):
        self.graph.add_edge(0, 2)

        self.assertTrue(self.graph.is_adjacent(0, 2))
        self.assertFalse(self.graph.is_adjacent(0, 4))

    def test_undirected_symmetry(self):
        self.graph.add_edge(0, 1)
        self.graph.add_edge(1, 3)

        self.assertEqual(
            self.graph.matrix[0][1],
            self.graph.matrix[1][0]
        )

    def test_directed_graph(self):
        directed_graph = GraphMatrix(3, directed=True)
        directed_graph.add_edge(0, 1)

        self.assertTrue(directed_graph.is_adjacent(0, 1))
        self.assertFalse(directed_graph.is_adjacent(1, 0))

    def test_invalid_vertex(self):
        with self.assertRaises(IndexError):
            self.graph.add_edge(0, 5)


# ==================================================
# TEST TUGAS 2: GRAPH LIST
# ==================================================

class TestGraphList(unittest.TestCase):

    def setUp(self):
        self.graph = GraphList(directed=False)

        edges = [
            ("Malang", "Surabaya"),
            ("Malang", "Blitar"),
            ("Surabaya", "Gresik"),
            ("Surabaya", "Mojokerto"),
            ("Blitar", "Kediri"),
            ("Mojokerto", "Kediri")
        ]

        for u, v in edges:
            self.graph.add_edge(u, v)

    def test_add_vertex(self):
        self.graph.add_vertex("Batu")

        self.assertIn("Batu", self.graph.adj_list)

    def test_add_edge(self):
        self.assertIn(
            "Surabaya",
            self.graph.adj_list["Malang"]
        )

        self.assertIn(
            "Malang",
            self.graph.adj_list["Surabaya"]
        )

    def test_bfs(self):
        result = self.graph.bfs("Malang")

        expected = [
            "Malang",
            "Surabaya",
            "Blitar",
            "Gresik",
            "Mojokerto",
            "Kediri"
        ]

        self.assertEqual(result, expected)

    def test_dfs(self):
        result = self.graph.dfs("Malang")

        expected = [
            "Malang",
            "Surabaya",
            "Gresik",
            "Mojokerto",
            "Kediri",
            "Blitar"
        ]

        self.assertEqual(result, expected)

    def test_invalid_bfs_start(self):
        with self.assertRaises(ValueError):
            self.graph.bfs("Jakarta")

    def test_invalid_dfs_start(self):
        with self.assertRaises(ValueError):
            self.graph.dfs("Jakarta")


# ==================================================
# TEST TUGAS 3: CYCLE DETECTION
# ==================================================

class TestCycleDetection(unittest.TestCase):

    def setUp(self):
        self.graph = GraphList(directed=False)

    def test_graph_has_cycle(self):
        edges = [
            ("Malang", "Surabaya"),
            ("Malang", "Blitar"),
            ("Surabaya", "Gresik"),
            ("Surabaya", "Mojokerto"),
            ("Blitar", "Kediri"),
            ("Mojokerto", "Kediri")
        ]

        for u, v in edges:
            self.graph.add_edge(u, v)

        self.assertTrue(self.graph.has_cycle_undirected())

    def test_graph_has_no_cycle(self):
        self.graph.add_edge("A", "B")
        self.graph.add_edge("B", "C")
        self.graph.add_edge("C", "D")

        self.assertFalse(self.graph.has_cycle_undirected())


# ==================================================
# TEST TUGAS 3: SHORTEST PATH BFS
# ==================================================

class TestShortestPath(unittest.TestCase):

    def setUp(self):
        self.graph = GraphList(directed=False)

        edges = [
            ("Malang", "Surabaya"),
            ("Malang", "Blitar"),
            ("Surabaya", "Gresik"),
            ("Surabaya", "Mojokerto"),
            ("Blitar", "Kediri"),
            ("Mojokerto", "Kediri")
        ]

        for u, v in edges:
            self.graph.add_edge(u, v)

    def test_shortest_path(self):
        result = self.graph.shortest_path_bfs(
            "Malang",
            "Kediri"
        )

        self.assertEqual(
            result,
            ["Malang", "Blitar", "Kediri"]
        )

    def test_shortest_path_hop_count(self):
        result = self.graph.shortest_path_bfs(
            "Malang",
            "Kediri"
        )

        self.assertEqual(len(result) - 1, 2)

    def test_start_equals_goal(self):
        result = self.graph.shortest_path_bfs(
            "Malang",
            "Malang"
        )

        self.assertEqual(result, ["Malang"])

    def test_invalid_start_or_goal(self):
        result = self.graph.shortest_path_bfs(
            "Malang",
            "Jakarta"
        )

        self.assertIsNone(result)

    def test_no_path(self):
        self.graph.add_vertex("Jakarta")

        result = self.graph.shortest_path_bfs(
            "Malang",
            "Jakarta"
        )

        self.assertIsNone(result)


# ==================================================
# MENJALANKAN SELURUH UNIT TEST
# ==================================================

if __name__ == "__main__":
    unittest.main(verbosity=2)
