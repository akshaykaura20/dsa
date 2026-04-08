# new_node─────► [data=5 | next=None]
# or
# [data=5 | next]─────► None
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

# new_linked_list─────► [head=None]
# or
# [head]─────► None
class LinkedList:
    def __init__(self):
        self.head = None

    # this fn returns an iterator object
    # we use another class's object for defining iterator of LinkedList
    def __iter__(self):
        return LinkedListIterator(self.head)

    # TC: O(1)
    def insert_node_at_beginning(self, data):
        new_node = Node(data)
        # [data=data | next]─────► None

        # head could be holding None or an existing node, which could be series of nodes already
        # [head]─────► None
        # or an existing node
        # [head]─────► [data=data | next]─────► [data=data | next]─────► ...

        # So, lets call this thing, whatever head is holding entirely as LL. And current scenario is
        # [data=data | next]─────► None
        # [head]─────► LL

        # head tells new_node: hold onto this thing (LL) of mine (and then i will hold you)
        new_node.next = self.head
        #       [data=data | next]
        #               │
        #               ▼
        # [head]─────► LL

        # and now i will hold you
        self.head = new_node
        # [head]─────► [data=data | next]─────► LL

    # TC: O(n)
    def insert_node_at_end(self, data):
        new_node = Node(data)
        # [data=data | next]─────► None
        # [head]─────► LL

        # if [head]─────► None
        if self.head is None:
            self.head = new_node # [head]─────► [data=data | next]─────► None
            return

        # we iterate to the end of LL object (self) and insert new node
        # IMP: here 'node' is a ref to the node in LL, not the actual node itself (see end of this class)
        for node in self:
            # when we reach the last node
            if node.next is None:
                # point the current last node to the new node
                node.next = new_node
                # [head]─────► [data=data | next]─────► [data=data | next]       None
                #                                                       │         ▲
                #                                                       ▼         │
                #                                                   [data=data | next]

    # TC: O(n)
    def insert_node_after_existing_node(self, existing_data, new_data):
        new_node = Node(new_data)
        # [data=new_data | next]─────► None
        # [head]─────► LL

        # if [head]─────► None
        if self.head is None:
            self.head = new_node # [head]─────► [data=new_data | next]─────► None
            return
        
        # we iterate to the node that matches given data in this LL object (self) and insert new node
        for node in self:
            # when find the given data node
            if node.data == existing_data:
                # point the new_node to the node next to existing node
                # [head]─────► [data=data | next]─────► [data=existing_data | next]─────► [data=data | next]─────► [data=data | next]
                #                                                                          ▲
                #                                                                          │
                #                                                       [data=new_data | next]
                new_node.next = node.next
                # point the matched node to the new node
                # [head]─────► [data=data | next]─────► [data=existing_data | next]       [data=data | next]─────► [data=data | next]
                #                                                              │           ▲
                #                                                              ▼           │
                #                                                       [data=new_data | next]
                node.next = new_node
                return
        raise SystemExit(f"Given data node: {existing_data} not found.")
    
    def insert_node_at_index(self, data, index):
        # if insertion is at index=0
        if index == 0:
            self.insert_node_at_beginning(data)
            return

        new_node = Node(data)
        # iterate to the index where insertion is needed
        itr = self.head
        for i in range(index - 1): # we stop one node before index node
            itr = itr.next
        
        # insert new node at index
        new_node.next = itr.next
        itr.next = new_node

    # TC: O(1)
    def delete_node_at_beginning(self):
        # [head]─────► [data=data | next]─────► [data=data | next]─────► [data=data | next]─────► None

        # if [head]─────► None
        if self.head is None:
            raise SystemExit ("Given LL is empty.")
        
        # move head to sec node
        self.head = self.head.next
        #                           [head] 
        #                             │
        #                             ▼
        # [data=data | next]─────► [data=data | next]─────► [data=data | next]──────► None
        
        # When this fn finishes, auto garbage collec will free the first redundant node
        # [head]─────► [data=data | next]─────► [data=data | next]─────► None
        # If you still wanted to, you could use a iterator to first node then free it using `del itr`.

    # TC: O(n)
    def delete_node_at_end(self):
        # [head]─────► [data=data | next]─────► [data=data | next]─────► [data=data | next]─────► None

        # if [head]─────► None
        if self.head is None:
            raise SystemExit ("Given LL is empty.")
        
        # take one iterator for now
        front_itr = self.head

        # if only one node in ll
        if front_itr.next is None:
            # point head to null (remove the only node in ll)
            self.head = None
            return
        
        # if more than one node in ll
        # we use another iterator that stays one node behind front itr
        back_itr = front_itr
        front_itr = front_itr.next
        #               back_itr                 front_itr
        #                   │                       │
        #                   ▼                       ▼
        # [head]─────► [data=data | next]─────► [data=data | next]─────► [data=data | next]─────► None

        # we iterate to the end of LL object (self) until front_itr.next is null and delete that last node
        while front_itr.next is not None:
            back_itr = front_itr
            front_itr = front_itr.next

        # loop stops at this state
        #                                           back_itr                 front_itr
        #                                               │                       │
        #                                               ▼                       ▼
        # [head]─────► [data=data | next]─────► [data=data | next]─────► [data=data | next]─────► None

        # delete the node pointed to by front_itr , i.e. the last one by removing its ref from previous one
        back_itr.next = None

        # [head]─────► [data=data | next]─────► [data=data | next]─────► None

    # TC: O(n)
    def delete_node_after_existing_node(self, existing_node):
        # [head]─────► [data=data | next]─────► [data=existing_node | next]─────► [data=data | next]─────► [data=data | next]─────► None

        # if [head]─────► None
        if self.head is None:
            raise SystemExit ("Given LL is empty.")
        
        # take one iterator for now
        primary_itr = self.head

        # we iterate to the end of LL object (self) until we find the match with given node or until primary_itr is null
        # when found, take another iterator to next node and delete it
        #
        #               primary_itr                 
        #                   │                       
        #                   ▼                       
        # [head]─────► [data=data | next]─────► [data=existing_node | next]─────► [data=data | next]─────► [data=data | next]─────► None
        while primary_itr is not None:
            if primary_itr.data == existing_node:
                secondary_itr = primary_itr.next # secondary_itr points to node to be deleted; could be none too!
                #                                           primary_itr                    secondary_itr       
                #                                               │                               │                    
                #                                               ▼                               ▼       
                # [head]─────► [data=data | next]─────► [data=existing_node | next]─────► [data=data | next] ─────► [data=data | next]─────► None
                
                # if only one node in ll; secondary_itr node is null
                #                  primary_itr                secondary_itr       
                #                     │                           │                    
                #                     ▼                           ▼       
                # [head]─────► [data=existing_node | next]─────► None
                if secondary_itr is None:
                    raise SystemExit(f"No node after given node: {existing_node}")
                
                # delete the secondary_itr node by changing ref of primary_itr node to next of secondary_itr node
                primary_itr.next = secondary_itr.next
                return
                # loop stops at this state
                #                                           primary_itr                 
                #                                               │                       
                #                                               ▼                       
                # [head]─────► [data=data | next]─────► [data=existing_node | next]─────►[REMOVED]─────► [data=data | next]─────► None
            
            # keep iterating
            secondary_itr = primary_itr
            primary_itr = primary_itr.next
        
        # flow reaches here only when match not found
        #                                                                                                               primary_itr             
        #                                                                                                                   │                    
        #                                                                                                                   ▼                    
        # [head]─────► [data=data | next]─────► [data=data | next]─────► [data=data | next]─────► [data=data | next]─────► None

        raise SystemExit(f"Given ref node {existing_node} not found in LL.")
    
    # TC: O(n)
    # In python, to delete all nodes, we can simply make head as null and then auto-gc will delete the entire ll with no reference
    # below code is a non-working way to mimick the `free()` memory
    def delete_all_nodes(self):
        # [head]─────► [data=data | next]─────► [data=existing_node | next]─────► [data=data | next]─────► [data=data | next]─────► None

        # if [head]─────► None
        if self.head is None:
            raise SystemExit ("Given LL is empty.")
        
        # mimick using c functions
        import ctypes
        libc = ctypes.CDLL("msvcrt.dll")

        # we iterate to the end of LL object (self) starting the itr from node no 2
        # head pointing one node before and freeing each head node 
        itr = self.head.next

        while itr is not None:
            # self.head.next = None
            libc.free(self.head)
            self.head = itr
            itr = itr.next
    
    
    # Identity vs Equality
    # == → Value Equality (Are these two objects equal in value?)
    # is → Identity (Are they the same object?)

    # In python, what happens when we do:
    # `if obj1 == obj2:`
    #   Calls type(obj1).__eq__(obj1, obj2)
    #   If not implemented → fallback behavior
    #   Returns True/False
    # For built-in types:
    #   int compares numeric value
    #   list compares element-by-element
    #   str compares characters
    # For custom classes:
    #   If you don’t define __eq__, it falls back to identity comparison (same as is).

    # What About Memory Addresses?
    # id(obj): returns the object’s memory identity (in CPython, the actual address).

    # TC: O(n)
    def is_circular(self):
        # if less than two one nodes
        if self.head is None or self.head.next is None:
            return False
        
        # Floyd’s Cycle Detection Algorithm (Tortoise & Hare)
        # we use two pointers: slow and fast
        # since circle could be a small portion of LL or the entire LL, we dont depend on head

        # slow: increment by 1 node
        # fast: increment by 2 nodes
        # ultimately in a circle, fast will catch-up with slow pointer

        slow = self.head
        fast = slow
        
        # we iterate until they catch up, or fast reaches end
        # notice we do two checks,
        # because fast jumps 2 nodes and if fast.next is null, then fast.next.next is invalid
        while (fast is not None) and (fast.next is not None):
            # move pointers fwd first
            slow = slow.next
            fast = fast.next.next

            # now check
            # if both point to the same node object
            if fast is slow:
                return True
        
        # if flow reaches here, its not circular
        return False


# When we ask for an iterator for LinkedList, this is how the objects are connected in memory.
#
#                              LinkedList
#                              └── head
#                                   │
# it─────► LinkedListIterator       ▼
#          └── current_node─────► Node
#                                 ├── data
#                                 └── next─────► Node
#                                                ├── data
#                                                └── next─────► ...
class LinkedListIterator:
    def __init__(self, head):
        self.current_node = head # this object of LinkedListIterator points to current node and starting with node where head points

    # returns an iterator object
    def __iter__(self):
        return self # this object of LinkedListIterator is iterator itself
    
    # stores the ref to current node of LL inside `current_node`, then moves iterator to next node and returns the stored current_node ref
    # note that this is REF or pointer to the nodes, NOT node themselves EVER !
    def __next__(self):
        if self.current_node is None:
            raise StopIteration
        
        node = self.current_node # store current node
        self.current_node = self.current_node.next # move iterator fwd by moving current node fwd
        return node


# When we do `for node in ll`, this is how the objects are connected in memory.
#
# STEP 1 — ll.__iter__() is called
#
#                              LinkedList
#                              └── head
#                                   │
# it─────► LinkedListIterator       ▼
#          └── current_node─────► Node A
#                                 ├── data
#                                 └── next─────► Node B
#                                                ├── data
#                                                └── next─────► Node C
#                                                               ├── data
#                                                               └── next─────► ...
#
#
# STEP 2 — First __next__() Call (still in loop's first iteration)
#
#                              LinkedList
#                              └── head
#                                   │
#                                   ▼
#                      node─────► Node A
#                                 ├── data                    LinkedListIterator ◄─────it
#                                 └── next─────► Node B ◄───── current_node──┘
#                                                ├── data
#                                                └── next─────► Node C
#                                                               ├── data
#                                                               └── next─────► ...
# 

arr = list(map(int, input("enter your list: ").split()))

ll = LinkedList()

for i in range(len(arr)):
    ll.insert_node_at_beginning(arr[i])

# for i in range(len(arr)):
#     ll.insert_node_at_end(arr[i])


# print("---LL before insertion---")
#
# for node in ll:
#     print(f"{node.data}─────► ", end="")

# ll.insert_node_after_existing_node(existing_data=4, new_data=3)

# print("\n---LL after insertion---")


# print("---LL before deletion---")
# for node in ll:
#     print(f"{node.data}─────► ", end="")
# ll.delete_node_at_beginning()
# print("\n---LL after deletion---")

# for node in ll:
#     print(f"{node.data}─────► ", end="")


# print("---LL before deletion---")
# for node in ll:
#     print(f"{node.data}─────► ", end="")
# ll.delete_node_at_end()
# print("\n---LL after deletion---")

# for node in ll:
#     print(f"{node.data}─────► ", end="")

# print("---LL before deletion---")
# for node in ll:
#     print(f"{node.data}─────► ", end="")
# ll.delete_node_after_existing_node(3)
# print("\n---LL after deletion---")

# for node in ll:
#     print(f"{node.data}─────► ", end="")


# DO NOT RUN THIS TO PREVENT MEM ERRORS
# print("---LL before deletion---")
# for node in ll:
#     print(f"{node.data}─────► ", end="")
# ll.delete_all_nodes()
# print("\n---LL after deletion---")

# for node in ll:
#     print(f"{node.data}─────► ", end="")



# Rules to remember:
#
# If __iter__() returns self,
# then the class must implement __next__().
# If __iter__() returns another object,
# then that other object must implement __next__().

# LinkedList stores reference to first Node.

# Each Node stores reference to next Node.

# Iterator stores reference to current Node.

# next() returns current Node and moves forward.

# StopIteration ends loop.

# ll → LinkedList → head → Node → Node → Node → None
# it → LinkedListIterator → current_node → Node


# How a list iterator object looks in memory?
#
#                                            nums
#                                             │
# it ─────► ListIterator                      ▼
#            ├── reference_to_list ─────► ListObject
#            └── current_index = 0        ├── size = 3
#                                         ├── capacity = maybe 4 or more
#                                         └── array_of_references ─────► [ refA , refB , refC ]
#                                                                         │      │      │
#                                                                         ▼      ▼      ▼
#                                                                         10     20     30