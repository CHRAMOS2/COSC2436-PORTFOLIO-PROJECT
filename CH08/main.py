"""
Lab: "Out of Balance" -- Binary Search Trees and Why Shape Matters

Part 1: Build a working BST (insert, search, height, in_order)
Part 2: Watch a BST degenerate into a linked list on sorted input
Part 3: Rotate to fix it (single rotations you implement, double
        rotations provided pre-written, then avl_insert)

Determinism note: every value in this file is hardcoded. No randomness,
no file I/O -- so results (heights, comparison counts) are always the
same every time you run this file.
"""


class BSTNode:
    """A single node in a binary search tree."""

    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None


# ---------------------------------------------------------------------------
# PART 1: Build a working BST
# ---------------------------------------------------------------------------
def insert(root, value):
    """
    Recursively insert `value` into the BST rooted at `root`.
    Returns the (possibly new) root of this subtree.

    Reminder: this is the SAME recursion shape as the Chapter 3 recursion
    lab -- base case is an empty spot (None), recursive case is
    "go left or go right" depending on the comparison.
    """
    # TODO: Base case - if root is None, create and return BSTNode(value)
    if root is None:
        return BSTNode(value)
    
    # TODO: Recursive case:
    #       if value < root.value -> root.left = insert(root.left, value)
    #       else                  -> root.right = insert(root.right, value)
    if value < root.value:
        root.left = insert(root.left, value)
    else:
        root.right = insert(root.right, value)
        
    # TODO: return root
    return root

def search(root, value):
    """
    Search for `value` starting at `root`.
    Returns a tuple: (found, comparisons)

    NOTE: fill in a short comment below explaining, in your own words,
    how this is the same idea as Chapter 1's binary search -- except we
    are walking left/right CHILD POINTERS instead of jumping to array
    indices with math.
    """
    # Pointer traversal operates similarly to binary search on a sorted array.
    comparisons = 0
    current = root
    while current is not None:
        comparisons += 1
        if current.value == value:
            return (True, comparisons)
        elif value < current.value:
            current = current.left
        else:
            current = current.right
    return (False, comparisons)

def height(root):
    """
    Return the height of the tree rooted at `root`.
    An empty tree (None) has height 0. A single node has height 1.
    """
    # TODO: base case - if root is None, return 0
    if root is None:
        return 0
    # TODO: recursive case - return 1 + max(height(root.left), height(root.right))
    return 1 + max(height(root.left), height(root.right))

def in_order(root, result=None):
    """
    In-order traversal (left, node, right). Returns a list of values in
    sorted order. This reuses the DFS pattern from the Chapter 7 lab.
    """
    if result is None:
        result = []
    # TODO: if root is None, just return result unchanged (base case)
    if root is None:
        return result
    # TODO: otherwise recurse left, append root.value, then recurse right
    in_order(root.left, result)
    result.append(root.value)
    in_order(root.right, result)
    return result

# ---------------------------------------------------------------------------
# PART 2: Watch it degenerate (constructed counterexample)
# ---------------------------------------------------------------------------
def compare_bst_shapes():
    """
    Build TWO trees from the SAME twelve values:
      - Tree A: values inserted in the mixed order given below
      - Tree B: the SAME values, inserted in already-sorted order

    Print for both trees:
      - height
      - in-order traversal (these should come out IDENTICAL -- that's the point)
      - comparisons needed to search for the LARGEST value

    Tree B should end up looking like a linked list wearing a tree costume.
    """
    mixed_order = [50, 30, 70, 20, 40, 60, 80, 10, 25, 35, 45, 65]
    sorted_order = sorted(mixed_order)
    largest_value = max(mixed_order)

    tree_a = None
    tree_b = None

    # Build tree_a
    for v in mixed_order:
        tree_a = insert(tree_a, v)

    # Build tree_b
    for v in sorted_order:
        tree_b = insert(tree_b, v)

    # Compute metrics
    height_a = height(tree_a)
    height_b = height(tree_b)
    inorder_a = in_order(tree_a)
    inorder_b = in_order(tree_b)
    _, comps_a = search(tree_a, largest_value)
    _, comps_b = search(tree_b, largest_value)

    print("Tree A height:", height_a)
    print("Tree B height:", height_b)
    print("Tree A in-order:", inorder_a)
    print("Tree B in-order:", inorder_b)
    print("Tree A search comparisons for largest value:", comps_a)
    print("Tree B search comparisons for largest value:", comps_b)

    # Explanation comment:
    # Sorted input causes every new node to be inserted on the right child pointer,
    # turning Tree B into a degenerate BST that behaves like a singly linked list with O(n) search.

    return tree_a, tree_b

# ---------------------------------------------------------------------------
# PART 3: Rotate to fix it
# ---------------------------------------------------------------------------

def balance_factor(node):
    """
    Return height(left subtree) - height(right subtree) for `node`.
    A balanced AVL node has a balance factor of -1, 0, or 1.
    """
    # TODO: handle node is None -> return 0
    # TODO: return height(node.left) - height(node.right)
    if node is None: 
        return 0
    return height(node.left) - height(node.right)
    return 0  # placeholder


def rotate_right(node):
    pivot = node.left
    node.left = pivot.right
    pivot.right = node
    return pivot
    """
    Single RIGHT rotation (fixes the LL case).

    TODO: draw your own before/after diagram here as a comment, e.g.:
        Before:                After:
              node                pivot
             /                   /    \
          pivot                 A     node
         /    \                        /
        A      B                      B
    """
    # TODO: let pivot = node.left
    # TODO: node.left = pivot.right
    # TODO: pivot.right = node
    # TODO: return pivot (the new subtree root)
    return node  # placeholder


def rotate_left(node):
    pivot = node.right
    node.right = pivot.left
    pivot.left = node
    return pivot
    """
    Single LEFT rotation (fixes the RR case).

    TODO: draw your own before/after diagram here as a comment, e.g.:
        Before:            After:
          node                pivot
             \               /    \
             pivot          node   B
             /   \             \
            A     B              A
    """
    # TODO: let pivot = node.right
    # TODO: node.right = pivot.left
    # TODO: pivot.left = node
    # TODO: return pivot (the new subtree root)
    return node  # placeholder


def rotate_left_right(node):
    """
    Double rotation for the LR case (pre-written for you):
    rotate node.left LEFT first, then rotate node RIGHT.
    """
    node.left = rotate_left(node.left)
    return rotate_right(node)


def rotate_right_left(node):
    """
    Double rotation for the RL case (pre-written for you):
    rotate node.right RIGHT first, then rotate node LEFT.
    """
    node.right = rotate_right(node.right)
    return rotate_left(node)

def avl_insert(root, value):
    if root is None:
        return BSTNode(value)
    
    if value < root.value:
        root.left = avl_insert(root.left, value)
    else:
        root.right = avl_insert(root.right, value)
        
    balance = balance_factor(root)
    
    # LL Case
    if balance > 1 and value < root.left.value:
        return rotate_right(root)
        
    # RR Case
    if balance < -1 and value > root.right.value:
        return rotate_left(root)
        
    # LR Case
    if balance > 1 and value > root.left.value:
        return rotate_left_right(root)
        
    # RL Case
    if balance < -1 and value < root.right.value:
        return rotate_right_left(root)
        
    return root

def avl_insert(root, value):
    if root is None:
        return BSTNode(value)
    
    if value < root.value:
        root.left = avl_insert(root.left, value)
    else:
        root.right = avl_insert(root.right, value)
        
    balance = balance_factor(root)
    
    # LL Case
    if balance > 1 and value < root.left.value:
        return rotate_right(root)
        
    # RR Case
    if balance < -1 and value > root.right.value:
        return rotate_left(root)
        
    # LR Case
    if balance > 1 and value > root.left.value:
        return rotate_left_right(root)
        
    # RL Case
    if balance < -1 and value < root.right.value:
        return rotate_right_left(root)
        
    return root

def avl_demo():
    sorted_order = sorted([50, 30, 70, 20, 40, 60, 80, 10, 25, 35, 45, 65])
    avl_root = None
    for v in sorted_order:
        avl_root = avl_insert(avl_root, v)
    print("AVL tree height after sorted insertion:", height(avl_root))

# ---------------------------------------------------------------------------
# REFLECTION
# ---------------------------------------------------------------------------

def print_reflection():
    """
    Fill in the table below as comments, comparing search/insert cost for:
      - a sorted array
      - a linked list
      - a balanced BST
    Then explain, in a sentence or two, why a database stores its indexes
    as a tree rather than a sorted array.
    """
    # TODO: Sorted array   - search: ???   insert: ???
    # TODO: Linked list    - search: ???   insert: ???
    # TODO: Balanced BST   - search: ???   insert: ???
    # TODO: Why does a database use a tree index instead of a sorted array?
    print("See comments above for the reflection table.")


def main():
    print("=== PART 1: Basic BST operations ===")
    root = None
    starter_values = [50, 30, 70, 20, 40]
    for v in starter_values:
        root = insert(root, v)
    print(in_order(root))
    print(height(root))
    found, comparisons = search(root, 40)
    print(found)
    print(comparisons)

    print("=== PART 2: Same values, different insertion order ===")
    compare_bst_shapes()

    print("=== PART 3: AVL rotations fix the shape ===")
    avl_demo()

    print("=== REFLECTION ===")
    print_reflection()


if __name__ == "__main__":
    main()
