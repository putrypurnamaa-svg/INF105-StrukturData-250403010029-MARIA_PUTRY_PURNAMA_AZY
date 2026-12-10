
import unittest

from praktikum_10 import (
    BSTNode,
    BinarySearchTree,
    right_rotate,
    left_rotate
)


class TestBinarySearchTree(unittest.TestCase):

    def setUp(self):
        """Membuat BST baru sebelum setiap pengujian."""
        self.bst = BinarySearchTree()

        data = [50, 30, 70, 20, 40, 60, 80]

        for angka in data:
            self.bst.insert(angka)

    def test_insert_and_inorder(self):
        """Menguji insert dan hasil Inorder Traversal."""
        self.assertEqual(
            self.bst.inorder_traversal(),
            [20, 30, 40, 50, 60, 70, 80]
        )

    def test_search(self):
        """Menguji pencarian data yang ada dan tidak ada."""
        self.assertTrue(self.bst.search(40))
        self.assertFalse(self.bst.search(99))

    def test_delete_all_cases(self):
        """Menguji penghapusan node dengan 0, 1, dan 2 anak."""

        # Kasus 1: Hapus node tanpa anak (20)
        self.bst.delete(20)
        self.assertEqual(
            self.bst.inorder_traversal(),
            [30, 40, 50, 60, 70, 80]
        )

        # Kasus 2: Hapus node dengan satu anak (30)
        self.bst.delete(30)
        self.assertEqual(
            self.bst.inorder_traversal(),
            [40, 50, 60, 70, 80]
        )

        # Kasus 3: Hapus node dengan dua anak (50)
        self.bst.delete(50)
        self.assertEqual(self.bst.root.key, 60)
        self.assertEqual(
            self.bst.inorder_traversal(),
            [40, 60, 70, 80]
        )

    def test_skewed_vs_balanced_height(self):
        """Menguji tinggi BST seimbang dan BST miring."""

        # BST seimbang
        balanced = BinarySearchTree()

        for angka in [50, 30, 70, 20, 40, 60, 80]:
            balanced.insert(angka)

        self.assertEqual(
            balanced.get_height(balanced.root),
            2
        )

        self.assertEqual(
            balanced.get_balance_factor(balanced.root),
            0
        )

        # BST miring
        skewed = BinarySearchTree()

        for angka in [10, 20, 30, 40]:
            skewed.insert(angka)

        self.assertEqual(
            skewed.get_height(skewed.root),
            3
        )

        self.assertEqual(
            skewed.get_balance_factor(skewed.root),
            -3
        )

    def test_avl_rotations(self):
        """Menguji rotasi AVL LL dan RR."""

        # Kasus LL: 30 -> 20 -> 10
        root_ll = BSTNode(30)
        root_ll.left = BSTNode(20)
        root_ll.left.left = BSTNode(10)

        new_root = right_rotate(root_ll)

        self.assertEqual(new_root.key, 20)
        self.assertEqual(new_root.left.key, 10)
        self.assertEqual(new_root.right.key, 30)

        # Kasus RR: 10 -> 20 -> 30
        root_rr = BSTNode(10)
        root_rr.right = BSTNode(20)
        root_rr.right.right = BSTNode(30)

        new_root_rr = left_rotate(root_rr)

        self.assertEqual(new_root_rr.key, 20)
        self.assertEqual(new_root_rr.left.key, 10)
        self.assertEqual(new_root_rr.right.key, 30)


if __name__ == "__main__":
    unittest.main()
