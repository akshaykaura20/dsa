# ==========================================================
# AVL TREE – EXAM REVISION
# ==========================================================

# 1️⃣ Why AVL Tree?
# ----------------------------------------------------------
# Problem in BST:
#   - If elements inserted in sorted order,
#     BST becomes SKEWED.
#
# Example (Right Skewed):
#     10
#       \
#        20
#          \
#           30
#             \
#              40
#
# Height = n
# Search time = O(n)  ❌ (Worst Case)


# 2️⃣ What is AVL Tree?
# ----------------------------------------------------------
# AVL Tree = Self-balancing Binary Search Tree
#
# It maintains height balance automatically.

# As category set: BT > BST > AVL

# 3️⃣ Balance Factor (VERY IMPORTANT)
# ----------------------------------------------------------
# Balance Factor (BF) of a node:
#
#   BF = Height(Left Subtree) - Height(Right Subtree)
#
# Allowed values:
#   -1, 0, +1
#
# If BF ∉ {-1, 0, +1}
#   → Tree is UNBALANCED
#   → Rotation required


# 4️⃣ Why AVL is Efficient?
# ----------------------------------------------------------
# Because height is always balanced:
#
#   Height ≈ log(n)
#
# So:
#   Search   → O(log n)
#   Insert   → O(log n)
#   Delete   → O(log n)


# 5️⃣ Key Comparison (BST vs AVL)
# ----------------------------------------------------------
#
# Normal BST:
#   Average Case → O(log n)
#   Worst Case   → O(n)
#
# AVL Tree:
#   Always       → O(log n)


# 6️⃣ Exam Memory Triggers
# ----------------------------------------------------------

# BST Problem → Skewed tree
# AVL Solution → Self-balance
# Balance Factor → Left Height - Right Height
# Valid BF → -1, 0, +1
# AVL Guarantee → Logarithmic Height


# 7️⃣ Quick Visual Concept
# ----------------------------------------------------------

# Balanced:
#         30
#        /  \
#      20    40
#
# BF of 30 = 1 - 1 = 0  ✔ Balanced

# Unbalanced:
#         30
#        /
#      20
#     /
#   10
#
# BF of 30 = 2 - 0 = +2  ❌ Not Allowed


# ==========================================================
# AVL TREE ROTATIONS – EXAM REVISION
# ==========================================================

# When inserting into AVL:
#   1️⃣ Insert like normal BST.
#   2️⃣ Move upward toward root.
#   3️⃣ Check Balance Factor (BF = Left Height - Right Height).
#   4️⃣ Fix the FIRST node where BF ∉ {-1, 0, +1}.


# ==========================================================
# 4 TYPES OF AVL IMBALANCES
# ==========================================================

# 1️⃣ LL (Left-Left) Case
# ----------------------------------------------------------
# Insertion in LEFT subtree of LEFT child.

# Structure:
#        A
#       /
#      B
#     /
#    C

# Fix:
#   → Single Right Rotation (Clockwise)

# Memory:
#   LL → Right Rotation


# 2️⃣ RR (Right-Right) Case
# ----------------------------------------------------------
# Insertion in RIGHT subtree of RIGHT child.

# Structure:
#    A
#      \
#       B
#         \
#          C

# Fix:
#   → Single Left Rotation (Anti-clockwise)

# Memory:
#   RR → Left Rotation


# 3️⃣ LR (Left-Right) Case
# ----------------------------------------------------------
# Insertion in RIGHT subtree of LEFT child.

# Structure:
#        A
#       /
#      B
#        \
#         C

# Fix:
#   Step 1 → Left Rotation on B
#   Step 2 → Right Rotation on A

# Memory:
#   LR → Double Rotation (Left then Right)


# 4️⃣ RL (Right-Left) Case
# ----------------------------------------------------------
# Insertion in LEFT subtree of RIGHT child.

# Structure:
#    A
#      \
#       B
#      /
#     C

# Fix:
#   Step 1 → Right Rotation on B
#   Step 2 → Left Rotation on A

# Memory:
#   RL → Double Rotation (Right then Left)


# ==========================================================
# QUICK ROTATION SUMMARY TABLE
# ==========================================================

# LL → Right Rotate
# RR → Left Rotate
# LR → Left then Right
# RL → Right then Left


# ==========================================================
# EXAM MEMORY TRICK
# ==========================================================

# Look at heavy side twice:
#
# Left-Left  → Rotate opposite (Right)
# Right-Right → Rotate opposite (Left)
#
# Zig-Zag cases:
# LR → Fix child first, then parent
# RL → Fix child first, then parent


# ==========================================================
# AVL TREE CONSTRUCTION & ROTATION COUNT – EXAM REVISION
# ==========================================================

# 1️⃣ Why AVL instead of BST?
# ----------------------------------------------------------
# BST Problem:
#   - Can become skewed (like linked list).
#   - Worst case search = O(n)

# AVL Solution:
#   - Self-balancing BST
#   - Height always ≈ log(n)
#   - Search, Insert, Delete → O(log n)


# 2️⃣ Core Concept – Balance Factor (BF)
# ----------------------------------------------------------
# BF = Height(Left Subtree) - Height(Right Subtree)

# Valid BF values:
#   -1, 0, +1

# If BF < -1 or BF > +1
#   → Node is unbalanced
#   → Rotation required


# 3️⃣ Steps to Construct AVL Tree
# ----------------------------------------------------------
# Step 1 → Insert node like normal BST.
# Step 2 → Move upward toward root.
# Step 3 → Calculate BF at each node.
# Step 4 → At FIRST unbalanced node:
#           Perform appropriate rotation.


# 4️⃣ Rotation Types Reminder
# ----------------------------------------------------------
# LL → Right Rotation
# RR → Left Rotation
# LR → Left + Right Rotation
# RL → Right + Left Rotation


# 5️⃣ How to Identify Rotation Type (Exam Trick)
# ----------------------------------------------------------
# Look at path from unbalanced node to inserted node.

# If path is:
#   Left → Left   → LL
#   Right → Right → RR
#   Left → Right  → LR
#   Right → Left  → RL


# 6️⃣ Counting Rotations (Important for Exams)
# ----------------------------------------------------------
# Each imbalance correction may require:
#   - 1 rotation (LL or RR)
#   - 2 rotations (LR or RL)

# During insertion:
#   Only FIRST unbalanced node is fixed.
#   After rotation, tree becomes balanced again.


# 7️⃣ Key Observations for Exam Questions
# ----------------------------------------------------------
# ✔ Not every insertion causes rotation.
# ✔ Only when BF goes outside [-1, 0, +1].
# ✔ Height change propagates upward.
# ✔ Worst-case rotations per insertion:
#     At most 1 (single) or 1 double rotation.


# ==========================================================
# QUICK MEMORY TRIGGERS
# ==========================================================

# Insert like BST.
# Check BF upward.
# Fix first imbalance.
# LL/RR → Single rotation.
# LR/RL → Double rotation.
# AVL → Always O(log n).