# FIFO: First ele in, is first one to be thrown out
#  
# front F (del/ dequeue)   rear R (add/ enqueue)
#   │                       │
#   ▼                       ▼ 
# ele0 ele1 ele2 ele3 ele4 ele5
#
# Operations:
#
# Enqueue: TC: O(1)
#   Check is_full
#   Add element at next index of R i.e. R + 1
#   Move R by one to new ele

# Dequeue: TC: O(1)
#   Check is_empty
#   Store the ele to be deleted at F so that we can return it
#   Delete element from front side F
#   Move F by one to next first ele
#   Note that by "delete" we mean, just move the pointer F.
#
#   Empty queue: F = R = -1
#   With repeated dequeue operations, when F == R, we store ele and then 
#       we must reset Fand R both to -1, indicating queue is now empty

# Frontpeek:
#   Read ele at front end

# Rearpeek:
#   Read ele at rear end

# is_empty:
#   Check if F == -1 (Array based)
#       true

# is_full:
#   Check if R == size -1 (Array based)
#       true
#

# Queue using LinkedList
#
# Since we need FIFO, we will:
#   Enqueue: Add new node at Rear R
#   Dequeue: Delete node at Front F
#
#
#
#
#
#
#
#
