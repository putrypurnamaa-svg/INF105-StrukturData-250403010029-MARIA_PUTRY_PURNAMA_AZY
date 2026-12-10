
# ==========================================
# PRAKTIKUM 10
# IMPLEMENTASI BINARY SEARCH TREE (BST)
# ==========================================


# ==========================================
# CLASS BST NODE
# ==========================================
class BSTNode:
    """Membuat simpul pada Binary Search Tree."""

    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None


# ==========================================
# CLASS BINARY SEARCH TREE
# ==========================================
class BinarySearchTree:
    """Implementasi Binary Search Tree."""

    def __init__(self):
        self.root = None

    # ==================================
    # TUGAS 1: INSERT
    # ==================================
    def insert(self, key):
        self.root = self._insert_recursive(self.root, key)

    def _insert_recursive(self, node, key):
        if node is None:
            return BSTNode(key)

        if key < node.key:
            node.left = self._insert_recursive(node.left, key)
        elif key > node.key:
            node.right = self._insert_recursive(node.right, key)

        return node

    # ==================================
    # TUGAS 1: SEARCH
    # ==================================
    def search(self, key):
        return self._search_recursive(self.root, key)

    def _search_recursive(self, node, key):
        if node is None:
            return False

        if key == node.key:
            return True
        elif key < node.key:
            return self._search_recursive(node.left, key)
        else:
            return self._search_recursive(node.right, key)

    # ==================================
    # TUGAS 1: INORDER TRAVERSAL
    # ==================================
    def inorder_traversal(self):
        result = []
        self._inorder_recursive(self.root, result)
        return result

    def _inorder_recursive(self, node, result):
        if node is not None:
            self._inorder_recursive(node.left, result)
            result.append(node.key)
            self._inorder_recursive(node.right, result)

    # ==================================
    # TUGAS 2: FIND MIN NODE
    # ==================================
    def find_min_node(self, node):
        current = node

        while current is not None and current.left is not None:
            current = current.left

        return current

    # ==================================
    # TUGAS 2: DELETE
    # ==================================
    def delete(self, key):
        self.root = self._delete_recursive(self.root, key)

    def _delete_recursive(self, node, key):
        if node is None:
            return None

        if key < node.key:
            node.left = self._delete_recursive(node.left, key)

        elif key > node.key:
            node.right = self._delete_recursive(node.right, key)

        else:
            # Kasus 1 dan 2: tidak punya anak atau satu anak
            if node.left is None:
                return node.right

            elif node.right is None:
                return node.left

            # Kasus 3: memiliki dua anak
            successor = self.find_min_node(node.right)
            node.key = successor.key

            node.right = self._delete_recursive(
                node.right, successor.key
            )

        return node

    # ==================================
    # TUGAS 3: MENGHITUNG TINGGI POHON
    # ==================================
    def get_height(self, node=None):
        if node is None:
            node = self.root

        return self._get_height_recursive(node)

    def _get_height_recursive(self, node):
        if node is None:
            return -1

        tinggi_kiri = self._get_height_recursive(node.left)
        tinggi_kanan = self._get_height_recursive(node.right)

        return 1 + max(tinggi_kiri, tinggi_kanan)

    # ==================================
    # TUGAS 3: BALANCE FACTOR
    # ==================================
    def get_balance_factor(self, node=None):
        if node is None:
            node = self.root

        if node is None:
            return 0

        return (
            self._get_height_recursive(node.left)
            - self._get_height_recursive(node.right)
        )


# ==========================================
# TUGAS 3: ROTASI KANAN (LL)
# Diletakkan di luar class agar bisa diimpor
# oleh test_praktikum_10.py
# ==========================================
def right_rotate(y):
    if y is None or y.left is None:
        return y

    x = y.left
    t2 = x.right

    x.right = y
    y.left = t2

    return x


# ==========================================
# TUGAS 3: ROTASI KIRI (RR)
# Diletakkan di luar class agar bisa diimpor
# oleh test_praktikum_10.py
# ==========================================
def left_rotate(x):
    if x is None or x.right is None:
        return x

    y = x.right
    t2 = y.left

    y.left = x
    x.right = t2

    return y


# ==========================================
# PROGRAM UTAMA
# ==========================================
if __name__ == "__main__":

    # ==================================
    # TUGAS 1: INSERT, SEARCH, INORDER
    # ==================================
    print("=== TUGAS 1 ===")

    bst = BinarySearchTree()

    for angka in [50, 30, 70, 20, 40, 60, 80]:
        bst.insert(angka)

    print("Inorder:", bst.inorder_traversal())
    print("Search 40:", bst.search(40))
    print("Search 99:", bst.search(99))

    # ==================================
    # TUGAS 2: DELETE
    # ==================================
    print("\n=== TUGAS 2 ===")

    bst_delete = BinarySearchTree()

    for angka in [50, 30, 70, 20, 40, 60, 80]:
        bst_delete.insert(angka)

    bst_delete.delete(20)
    print("Hapus 20:", bst_delete.inorder_traversal())

    bst_delete.delete(30)
    print("Hapus 30:", bst_delete.inorder_traversal())

    bst_delete.delete(50)
    print("Hapus 50:", bst_delete.inorder_traversal())
    print("Root baru:", bst_delete.root.key)

    # ==================================
    # TUGAS 3: BST SEIMBANG
    # ==================================
    print("\n=== TUGAS 3 ===")

    bst_balanced = BinarySearchTree()

    for angka in [40, 20, 60, 10, 30, 50, 70]:
        bst_balanced.insert(angka)

    print(
        "Tinggi BST seimbang:",
        bst_balanced.get_height(bst_balanced.root)
    )

    print(
        "Balance Factor BST seimbang:",
        bst_balanced.get_balance_factor(bst_balanced.root)
    )

    # ==================================
    # TUGAS 3: BST MIRING
    # ==================================
    bst_skewed = BinarySearchTree()

    for angka in [10, 20, 30, 40, 50, 60, 70]:
        bst_skewed.insert(angka)

    print(
        "\nTinggi BST miring sebelum rotasi:",
        bst_skewed.get_height(bst_skewed.root)
    )

    print(
        "Balance Factor BST miring sebelum rotasi:",
        bst_skewed.get_balance_factor(bst_skewed.root)
    )

    # ==================================
    # TUGAS 3: LEFT ROTATION
    # ==================================
    bst_skewed.root = left_rotate(bst_skewed.root)

    print(
        "\nTinggi BST setelah Left Rotation:",
        bst_skewed.get_height(bst_skewed.root)
    )

    print(
        "Balance Factor setelah Left Rotation:",
        bst_skewed.get_balance_factor(bst_skewed.root)
    )

    print(
        "Inorder setelah rotasi:",
        bst_skewed.inorder_traversal()
    )

    # ==================================
    # SIMULASI ROTASI AVL: LL
    # ==================================
    print("\n=== SIMULASI ROTASI AVL ===")

    ll_tree = BinarySearchTree()

    for angka in [30, 20, 10]:
        ll_tree.insert(angka)

    ll_tree.root = right_rotate(ll_tree.root)

    print("Rotasi LL:", ll_tree.inorder_traversal())
    print("Root LL:", ll_tree.root.key)

    # ==================================
    # SIMULASI ROTASI AVL: RR
    # ==================================
    rr_tree = BinarySearchTree()

    for angka in [10, 20, 30]:
        rr_tree.insert(angka)

    rr_tree.root = left_rotate(rr_tree.root)

    print("Rotasi RR:", rr_tree.inorder_traversal())
    print("Root RR:", rr_tree.root.key)

    # ==================================
    # SIMULASI ROTASI AVL: LR
    # ==================================
    lr_tree = BinarySearchTree()

    for angka in [30, 10, 20]:
        lr_tree.insert(angka)

    lr_tree.root.left = left_rotate(lr_tree.root.left)
    lr_tree.root = right_rotate(lr_tree.root)

    print("Rotasi LR:", lr_tree.inorder_traversal())
    print("Root LR:", lr_tree.root.key)

    # ==================================
    # SIMULASI ROTASI AVL: RL
    # ==================================
    rl_tree = BinarySearchTree()

    for angka in [10, 30, 20]:
        rl_tree.insert(angka)

    rl_tree.root.right = right_rotate(rl_tree.root.right)
    rl_tree.root = left_rotate(rl_tree.root)

    print("Rotasi RL:", rl_tree.inorder_traversal())
    print("Root RL:", rl_tree.root.key)
