# ==========================================================
# RED-BLACK TREE – EXAM REVISION
# ==========================================================

# 1️⃣ What is Red-Black Tree?
# ----------------------------------------------------------
# A self-balancing Binary Search Tree (BST).
# Maintains balance using COLOR rules.
#
# Search / Insert / Delete → O(log n)


# 2️⃣ Node Structure
# ----------------------------------------------------------
# Each node contains:
#   - Key
#   - Left pointer
#   - Right pointer
#   - Color (Red or Black)
#
# Color can be stored using 1 bit.


# ==========================================================
# 3️⃣ FIVE IMPORTANT PROPERTIES (VERY IMPORTANT FOR EXAM)
# ==========================================================

# Property 1️⃣: Every node is either RED or BLACK.

# Property 2️⃣: Root is always BLACK.

# Property 3️⃣: No two RED nodes adjacent.
#               (A red node cannot have a red parent or child.)

# Property 4️⃣: Black Depth Property
#               Every path from a node to its NIL leaves
#               must contain SAME number of BLACK nodes.

# Property 5️⃣: All NIL (null) leaf nodes are BLACK.
#               (They do not store data.)


# ==========================================================
# 4️⃣ Why Red-Black Tree Works
# ==========================================================

# These properties ensure:
#   Height ≤ 2 * log(n)
#   Therefore operations stay O(log n)


# ==========================================================
# 5️⃣ Comparison with AVL
# ==========================================================

# AVL → Strictly height balanced
# RBT → Less strict balance
#
# AVL → Faster search
# RBT → Fewer rotations during insertion/deletion
#
# Both → O(log n)


# ==========================================================
# 6️⃣ Quick Example Structure
# ==========================================================

#         (B) 30
#        /        \
#    (R)20       (R)40
#     /  \         /  \
# (B)10 (B)25   (B)35 (B)50
#
# ✔ Root black
# ✔ No red-red parent-child
# ✔ Same black count on all root→leaf paths


# ==========================================================
# 7️⃣ ULTRA-FAST MEMORY TRICK
# ==========================================================

# 5 Rules:
#   Color
#   Root Black
#   No Red-Red
#   Equal Black Height
#   NIL Black

# RBT = Balanced BST using colors
# Height ≈ log n