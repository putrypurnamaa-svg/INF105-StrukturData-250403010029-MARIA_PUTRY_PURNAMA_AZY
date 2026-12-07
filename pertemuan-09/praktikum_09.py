
from custom_queue import LinkedQueue


class TreeNode:
    """Representasi simpul tunggal pada Binary Tree."""

    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


class BinaryTree:
    """Implementasi Binary Tree Kustom dari Nol."""

    def __init__(self, root_data=None):
        self.root = TreeNode(root_data) if root_data is not None else None

    # TUGAS 1: ANALISIS PROPERTI POHON

    def get_height(self, node):
        """Menghitung tinggi pohon berdasarkan jumlah edge."""

        if node is None:
            return -1

        left_height = self.get_height(node.left)
        right_height = self.get_height(node.right)

        return 1 + max(left_height, right_height)

    def count_nodes(self, node):
        """Menghitung jumlah total simpul dalam pohon."""

        if node is None:
            return 0

        return 1 + self.count_nodes(node.left) + self.count_nodes(node.right)

    def count_leaves(self, node):
        """Menghitung jumlah simpul daun."""

        if node is None:
            return 0

        if node.left is None and node.right is None:
            return 1

        return self.count_leaves(node.left) + self.count_leaves(node.right)

    # TUGAS 2: DFS TRAVERSAL

    def preorder_traversal(self, node, result=None):
        """Penelusuran NLR (Node -> Left -> Right)."""

        if result is None:
            result = []

        if node is not None:
            result.append(node.data)
            self.preorder_traversal(node.left, result)
            self.preorder_traversal(node.right, result)

        return result

    def inorder_traversal(self, node, result=None):
        """Penelusuran LNR (Left -> Node -> Right)."""

        if result is None:
            result = []

        if node is not None:
            self.inorder_traversal(node.left, result)
            result.append(node.data)
            self.inorder_traversal(node.right, result)

        return result

    def postorder_traversal(self, node, result=None):
        """Penelusuran LRN (Left -> Right -> Node)."""

        if result is None:
            result = []

        if node is not None:
            self.postorder_traversal(node.left, result)
            self.postorder_traversal(node.right, result)
            result.append(node.data)

        return result

    # TUGAS 3: BFS / LEVEL ORDER

    def level_order_traversal(self):
        """Penelusuran BFS menggunakan LinkedQueue kustom."""

        if self.root is None:
            return []

        result = []
        queue = LinkedQueue()
        queue.enqueue(self.root)

        while not queue.is_empty():
            current = queue.dequeue()
            result.append(current.data)

            if current.left is not None:
                queue.enqueue(current.left)

            if current.right is not None:
                queue.enqueue(current.right)

        return result


# TUGAS 3: REKONSTRUKSI POHON

def build_tree_from_traversal(preorder_list, inorder_list):
    """Merekonstruksi Binary Tree dari Pre-Order dan In-Order."""

    if not preorder_list or not inorder_list:
        return None

    root_val = preorder_list[0]
    root = TreeNode(root_val)

    mid_idx = inorder_list.index(root_val)

    root.left = build_tree_from_traversal(
        preorder_list[1:mid_idx + 1],
        inorder_list[:mid_idx]
    )

    root.right = build_tree_from_traversal(
        preorder_list[mid_idx + 1:],
        inorder_list[mid_idx + 1:]
    )

    return root


# STUDI KASUS: UKURAN DIREKTORI

def calculate_total_size(node):
    """Menghitung total ukuran direktori menggunakan Post-Order."""

    if node is None:
        return 0

    left_size = calculate_total_size(node.left)
    right_size = calculate_total_size(node.right)

    return node.data + left_size + right_size


# PROGRAM UTAMA


if __name__ == "__main__":

    # ==========================================
    # MEMBANGUN STRUKTUR BINARY TREE
    # ==========================================

    tree = BinaryTree('A')

    # Membuat anak dari A
    tree.root.left = TreeNode('B')
    tree.root.right = TreeNode('C')

    # Membuat anak dari B
    tree.root.left.left = TreeNode('D')
    tree.root.left.right = TreeNode('E')

    # Membuat anak kanan dari C
    tree.root.right.right = TreeNode('F')

    # ==========================================
    # TUGAS 1: PROPERTI BINARY TREE
    # ==========================================

    print("=== TUGAS 1: PROPERTI BINARY TREE ===")
    print("Tinggi Pohon:", tree.get_height(tree.root))
    print("Jumlah Node:", tree.count_nodes(tree.root))
    print("Jumlah Leaf:", tree.count_leaves(tree.root))

    print("""
        [A]
       /   \\
     [B]   [C]
     / \\     \\
   [D] [E]   [F]
""")

    # ==========================================
    # TUGAS 2: DFS TRAVERSAL
    # ==========================================

    print("\n=== TUGAS 2: DFS TRAVERSAL ===")
    print("Pre-Order:", tree.preorder_traversal(tree.root))
    print("In-Order:", tree.inorder_traversal(tree.root))
    print("Post-Order:", tree.postorder_traversal(tree.root))

    # ==========================================
    # STUDI KASUS UKURAN DIREKTORI
    # ==========================================

    directory = BinaryTree(0)
    directory.root.left = TreeNode(0)
    directory.root.right = TreeNode(0)
    directory.root.left.left = TreeNode(2400)
    directory.root.left.right = TreeNode(600)
    directory.root.right.right = TreeNode(15000)

    total = calculate_total_size(directory.root)

    print("\n=== STUDI KASUS UKURAN DIREKTORI ===")
    print("Total Ukuran Direktori:", total, "KB")

    # ==========================================
    # TUGAS 3: BFS TRAVERSAL
    # ==========================================

    print("\n=== TUGAS 3: BFS TRAVERSAL ===")
    print("Level Order:", tree.level_order_traversal())

    # ==========================================
    # REKONSTRUKSI BINARY TREE
    # ==========================================

    pre_seq = ['A', 'B', 'D', 'E', 'C', 'F']
    in_seq = ['D', 'B', 'E', 'A', 'C', 'F']

    reconstructed_root = build_tree_from_traversal(
        pre_seq, in_seq
    )

    temp_tree = BinaryTree()
    temp_tree.root = reconstructed_root

    print("\n=== REKONSTRUKSI BINARY TREE ===")
    print("Hasil Pre-Order:",
          temp_tree.preorder_traversal(temp_tree.root))
    print("Hasil In-Order:",
          temp_tree.inorder_traversal(temp_tree.root))
    print("Hasil Post-Order:",
          temp_tree.postorder_traversal(temp_tree.root))
