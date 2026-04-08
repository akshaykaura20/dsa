# ==========================================
# BINARY SEARCH TREE (BST) – EXAM REVISION
# ==========================================

# 1️⃣ Binary Tree Basics
#   - Each node can have 0, 1, or 2 children.
#   - No ordering rule in a normal Binary Tree.

# 2️⃣ What Makes It a BST?
#   - Left Subtree  → All keys < Root
#   - Right Subtree → All keys > Root
#   - Rule applies RECURSIVELY to every node.

# Example:
#            50
#           /  \
#          30   70
#         / \   / \
#        20 40 60 80

# ✔ 30 < 50 < 70
# ✔ 20 < 30 < 40
# ✔ 60 < 70 < 80


# 3️⃣ Why BST is Important?
#   - Searching becomes efficient.
#   - Instead of O(n) (linear search),
#     BST gives O(log n) in balanced case.


# 4️⃣ Handling Duplicate Keys
#   - Typically keys are unique (most cases).
#   - If duplicates allowed:
#       Option 1 → Left-biased (duplicates go to left)
#       Option 2 → Right-biased (duplicates go to right)
#   - IMPORTANT: Follow only ONE pattern consistently.


# 5️⃣ Important BST Properties

# 🔹 Inorder Traversal
#   - Always gives SORTED order (ascending).
#   - If inorder is not sorted → Not a valid BST.

# 🔹 Smallest Element
#   - Go extreme LEFT.
#   - Leftmost node = Minimum.

# 🔹 Largest Element
#   - Go extreme RIGHT.
#   - Rightmost node = Maximum.


# 6️⃣ Height & Time Complexity

#   - Height (h) ≈ log(n) for balanced BST.
#   - Search time = O(h)

#   Balanced BST → O(log n)
#   Skewed BST   → O(n)  (worst case)


# ==========================================
# QUICK MEMORY TRIGGERS
# ==========================================

# BST Rule → Left < Root < Right
# Inorder  → Sorted
# Min      → Leftmost
# Max      → Rightmost
# Search   → Depends on Height
# Balanced → O(log n)
# Skewed   → O(n)


# ==========================================
# BST DELETION – EXAM REVISION
# ==========================================

# 3 CASES OF DELETION IN BST

# 1️⃣ Deleting a Leaf Node (0 children)
#   - Simply remove the node.
#   - No rearrangement needed.
#   - BST property remains valid.

# Example:
#        50
#       /  \
#      30   70
#     /
#    20   ← delete 20 (leaf)

# Just remove 20.


# 2️⃣ Deleting a Node with ONE Child
#   - Connect the child directly to the parent.
#   - Bypass the deleted node.

# Example:
#        50
#       /
#      30
#        \
#         40  ← delete 30

# After deletion:
#        50
#       /
#      40


# 3️⃣ Deleting a Node with TWO Children (Most Important Case)
#   - Replace the node with:
#
#     Option 1 → Inorder Predecessor
#        = Largest element in LEFT subtree
#
#     Option 2 → Inorder Successor
#        = Smallest element in RIGHT subtree
#
#   - After replacing, delete that predecessor/successor node
#     (which will now fall into Case 1 or Case 2).


# Example:
#            50
#           /  \
#          30   70
#         / \   / \
#        20 40 60 80
#
# Delete 50:
#
# Inorder predecessor = 40 (max in left subtree)
# OR
# Inorder successor   = 60 (min in right subtree)


# ==========================================
# QUICK MEMORY TRIGGER
# ==========================================

# 0 Child → Just Delete
# 1 Child → Bypass
# 2 Child → Replace (Pred or Succ)

# Pred → Max Left
# Succ → Min Right


# ==========================================
# TREE TRAVERSALS – EXAM REVISION
# ==========================================

# Tree Traversal = Visiting every node exactly once.

# There are 3 DFS Traversals:
#   1️⃣ Preorder
#   2️⃣ Inorder
#   3️⃣ Postorder


# Assume Example Tree:
#
#            A
#           / \
#          B   C
#         / \
#        D   E


# 1️⃣ PREORDER (Root → Left → Right)
#   - Visit Root first
#   - Traverse Left subtree
#   - Traverse Right subtree
#
# Pattern:  R L R
#
# Example Output:
#   A B D E C


# 2️⃣ INORDER (Left → Root → Right)
#   - Traverse Left subtree
#   - Visit Root
#   - Traverse Right subtree
#
# Pattern:  L R R
#
# Example Output:
#   D B E A C
#
# IMPORTANT:
#   In BST → Inorder traversal gives SORTED order.


# 3️⃣ POSTORDER (Left → Right → Root)
#   - Traverse Left subtree
#   - Traverse Right subtree
#   - Visit Root at the end
#
# Pattern:  L R R (Root last)
#
# Example Output:
#   D E B C A


# ==========================================
# MEMORY TRICK (VERY IMPORTANT)
# ==========================================

# Preorder  → Root first
# Inorder   → Root middle
# Postorder → Root last

# Or simply:
# Pre  → R L R
# In   → L R R
# Post → L R R (Root at end)


# ==========================================
# EXAM IDENTIFICATION TRICK
# ==========================================

# 1️⃣ Circle the Root.
# 2️⃣ Ask: When is root visited?
#    - First  → Preorder
#    - Middle → Inorder
#    - Last   → Postorder


# =========================================================
# FIND POSTORDER OF BST GIVEN PREORDER – EXAM REVISION
# =========================================================

# GIVEN:
#   Preorder traversal of a BST.

# GOAL:
#   Find Postorder traversal.


# -----------------------------------------
# 1️⃣ Important BST Property
# -----------------------------------------

# In BST:
#   Inorder traversal ALWAYS gives SORTED order (ascending).

# So if preorder is given:
#   → Sort the elements
#   → That sorted list = Inorder traversal


# -----------------------------------------
# 2️⃣ Traversal Rules Reminder
# -----------------------------------------

# Preorder  → Root, Left, Right
# Inorder   → Left, Root, Right
# Postorder → Left, Right, Root


# -----------------------------------------
# 3️⃣ Method 1 (Conceptual / Safe Method)
# -----------------------------------------

# Step 1: Given Preorder
# Step 2: Sort elements → get Inorder
# Step 3: Construct BST using:
#         Preorder + Inorder
# Step 4: Perform Postorder traversal


# -----------------------------------------
# 4️⃣ Shortcut Method (Exam Trick)
# -----------------------------------------

# For BST:
# In preorder:
#   - First element = Root
#   - All elements smaller than root → Left subtree
#   - All elements greater than root → Right subtree

# Recursively apply this idea.


# -----------------------------------------
# Example:
# -----------------------------------------

# Preorder:  50 30 20 40 70 60 80

# Root = 50
# Left subtree elements  = 30 20 40
# Right subtree elements = 70 60 80

# Recursively divide.

# Final Postorder:
# 20 40 30 60 80 70 50


# -----------------------------------------
# Memory Trick (VERY IMPORTANT)
# -----------------------------------------

# Preorder → Root first
# Postorder → Root last

# So:
#   Identify root from preorder
#   Divide left (< root)
#   Divide right (> root)
#   Output in L R Root order


# -----------------------------------------
# GATE / SEBI Trick Insight
# -----------------------------------------

# - You do NOT need to draw full tree if careful.
# - Just use:
#     Root → Split → Recurse → L R Root
#
# - In BST:
#     Inorder always sorted.



# ==========================================================
# BST SEARCH PATH VALIDATION – EXAM REVISION
# ==========================================================

# TYPE OF QUESTION:
#   Given multiple sequences.
#   Identify which sequence represents the correct
#   search path for a key (even if key is NOT present).

# IMPORTANT:
#   Key may NOT exist in BST.
#   But the SEARCH PATH must still obey BST rules.


# ----------------------------------------------------------
# 1️⃣ Core BST Search Rule
# ----------------------------------------------------------

# For any node:
#   If key < node → go LEFT
#   If key > node → go RIGHT

# While searching:
#   You are narrowing the valid range of values.


# ----------------------------------------------------------
# 2️⃣ Very Important Concept – VALID RANGE
# ----------------------------------------------------------

# During search, maintain allowable range:

# Initially:
#   Range = (-∞, +∞)

# Each move restricts range:

# If you move LEFT of X:
#   New upper bound = X

# If you move RIGHT of X:
#   New lower bound = X

# Every next node in sequence MUST lie within this range.


# ----------------------------------------------------------
# 3️⃣ How to Check Given Sequence (Exam Method)
# ----------------------------------------------------------

# Suppose searching for key K.

# For each element in sequence:
#   1. It must follow correct LEFT/RIGHT rule.
#   2. It must lie inside current valid range.
#   3. Range must update correctly.

# If any violation occurs → Sequence INVALID.


# ----------------------------------------------------------
# 4️⃣ Common Reasons Sequences Become INVALID
# ----------------------------------------------------------

# ❌ A value appears in wrong subtree.
# ❌ A node violates allowed min/max range.
# ❌ A smaller value appears after going right.
# ❌ A larger value appears after going left.


# ----------------------------------------------------------
# 5️⃣ Exam Trick Insight
# ----------------------------------------------------------

# You do NOT need to construct full BST.

# Just:
#   - Track range (min, max)
#   - Apply left/right rule
#   - Check violations immediately

# This saves time in competitive exams.


# ----------------------------------------------------------
# 6️⃣ Quick Memory Trigger
# ----------------------------------------------------------

# Search in BST = Range Shrinking

# Start:
#   (-∞, +∞)

# Go Left  → shrink upper bound
# Go Right → shrink lower bound

# Every next value must lie inside range.