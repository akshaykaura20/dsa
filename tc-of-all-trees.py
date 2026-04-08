# ==========================================================
# TREE TIME COMPLEXITIES – EXAM REVISION
# ==========================================================

# ==========================================================
# 1️⃣ SEARCH OPERATION
# ==========================================================

# -------------------------
# 🌳 Binary Tree
# -------------------------
# Best Case    → O(1)  (element at root)
# Average Case → O(n)
# Worst Case   → O(n)
#
# Reason:
#   No ordering rule.
#   May need to scan entire tree.


# -------------------------
# 🌳 Binary Search Tree (BST)
# -------------------------
# Best Case    → O(1)  (element at root)
# Average Case → O(log n)
# Worst Case   → O(n)  (skewed tree)
#
# Reason:
#   Search space halves each step (like binary search).
#   But can degrade to linked list.


# -------------------------
# 🌳 AVL Tree
# -------------------------
# Best Case    → O(log n)
# Average Case → O(log n)
# Worst Case   → O(log n)
#
# Reason:
#   Always balanced.
#   Height ≈ log(n).


# -------------------------
# 🌳 Heap (Min/Max Heap)
# -------------------------
# Best Case    → O(1)  (if element at root)
# Worst Case   → O(n)  (no ordering except root)
#
# Reason:
#   Heap guarantees only root property,
#   not full ordering like BST.


# ==========================================================
# 2️⃣ FIND MINIMUM ELEMENT
# ==========================================================

# -------------------------
# Binary Tree
# -------------------------
# O(n) in all cases
# Must scan entire tree.


# -------------------------
# Binary Search Tree (BST)
# -------------------------
# Best Case  → O(1)  (if root is smallest)
# Average    → O(log n)
# Worst Case → O(n)  (left-skewed tree)
#
# Rule:
#   Minimum = Leftmost node.


# -------------------------
# AVL Tree
# -------------------------
# O(log n) in all cases
# Height always balanced.
# Minimum = Leftmost path.


# -------------------------
# Min Heap
# -------------------------
# O(1)
# Minimum always at root.


# -------------------------
# Max Heap
# -------------------------
# O(n)
# Minimum can be any leaf.
# Must scan last level (~ n/2 nodes).


# ==========================================================
# QUICK MEMORY TABLE
# ==========================================================

# Search:
# Binary Tree → O(n)
# BST          → O(log n) avg, O(n) worst
# AVL          → O(log n) always
# Heap         → O(n) worst

# Find Min:
# Binary Tree → O(n)
# BST         → O(log n)
# AVL         → O(log n)
# Min Heap    → O(1)
# Max Heap    → O(n)