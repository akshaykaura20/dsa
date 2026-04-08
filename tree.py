# ================================
# SEBI IT PHASE 2 – TREE REVISION
# ================================

# 1️⃣ TREE
# Definition:
#   - A hierarchical, non-linear data structure.
#   - One Root node.
#   - No cycles.
#   - n nodes → n-1 edges.

# Diagram:
#         A (Root)
#        / \
#       B   C
#      / \
#     D   E

# Identify:
#   ✔ One root
#   ✔ Parent-child structure
#   ✔ No loops


# 2️⃣ BINARY TREE
# Definition:
#   - A tree where each node has at most 2 children.

# Diagram:
#         A
#        / \
#       B   C
#      /
#     D

# Identify:
#   ✔ Max 2 children (0, 1, or 2 allowed)


# 3️⃣ STRICT / FULL BINARY TREE
# Definition:
#   - Every node has either 0 or 2 children.
#   - No node has exactly 1 child.

# Diagram:
#         A
#        / \
#       B   C
#          / \
#         D   E

# Identify:
#   ✔ Only 0 or 2 children
#   ❌ Single child not allowed


# 4️⃣ ALMOST COMPLETE BINARY TREE
# Definition:
#   - All levels fully filled
#   - Except possibly last level
#   - Last level filled LEFT to RIGHT
# OR in level-order traversal of a tree, Once a NULL appears, no more nodes should appear after it

# Diagram:
#         A
#        / \
#       B   C
#      / \  /
#     D  E F

# Identify:
#   ✔ Left aligned
#   ✔ No gaps in between


# 5️⃣ COMPLETE/ PERFECT BINARY TREE
# Definition:
#   - All levels filled
#   - NO HOLES


# 6️⃣ BINARY SEARCH TREE (BST)
# Definition:
#   - Left subtree  < Root
#   - Right subtree > Root
#   - Rule applies recursively

# Diagram:
#          50
#         /  \
#        30   70
#       / \   / \
#      20 40 60 80

# Identify:
#   ✔ Inorder traversal gives sorted order
#   ✔ Left < Root < Right


# ================================
# QUICK MEMORY TRIGGERS
# ================================

# Binary  → Max 2 children
# Strict  → No single child
# Complete → Left packed
# BST     → Ordered (Left < Root < Right)

