# new_node─────► [pre=None | data=5 | next=None]
# or
# None ◄───── [pre=None | data=5 | next]─────► None
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
        self.pre = None

# new_linked_list─────► [head=None]
# or
# [head]─────► None
class DoublyLinkedList:
    def __init__(self):
        self.head = None

    # this fn returns an iterator object
    # we use another class's object for defining iterator of DoublyLinkedList
    def __iter__(self):
        return LinkedListIterator(self.head)
    
    # TC: O(1)
    def insert_node_at_beginning(self, data):
        new_node = Node(data)
        # None ◄───── [pre | data=data | next]─────► None

        # head could be holding None or an existing node, which could be series of nodes already
        # [head]─────► None
        # or an existing node
        # [head]─────► [pre=None | data=data | next] ◄──────► [pre | data=data | next] ◄──────► [pre | data=data | next] ◄──────► ...

        # So, lets call this thing, whatever head is holding entirely as LL. And current scenario is
        # None ◄───── [pre | data=data | next]─────► None
        # [head]─────► LL

        # if LL is null i.e. no node in LL, simply add new node
        if self.head is None:
            self.head = new_node
            return

        # first, the existing head node of ll must be pointed backwards to new node we are about to add
        self.head.pre = new_node
        #          [pre=None | data=data | next]
        #                           ▲
        #                           │
        #            [head]─────► [pre | data=data | next] ◄──────► ...

        # now head tells new_node: hold onto this thing (LL) of mine (and then i will hold you)
        new_node.next = self.head
        #          [pre=None | data=data | next]
        #                           ▲       │ 
        #                           │       ▼
        #            [head]─────► [pre | data=data | next] ◄──────► ...

        # and now i will hold you
        self.head = new_node
        # [head]─────► [pre=None | data=data | next]
        #                           ▲       │ 
        #                           │       ▼
        #              [pre | data=data | next] ◄──────► ...


# When we ask for an iterator for DoublyLinkedList, this is how the objects are connected in memory.
#
#                              DoublyLinkedList
#                              └── head
#                                   │
# it─────► LinkedListIterator       ▼
#          └── current_node─────► Node
#                                 ├── pre=None
#                                 ├── data    ◄───────────|
#                                 └── next─────► Node     │
#                                                ├── pre──┘
#                                                ├── data
#                                                └── next─────► ...
class LinkedListIterator:
    def __init__(self, head):
        self.current_node = head # this object of LinkedListIterator points to current node and starting with node where head points

    # returns an iterator object
    def __iter__(self):
        return self # this object of LinkedListIterator is iterator itself
    
    # stores the ref to current node that `current_node` points to, then moves iterator to next node and returns the stored current_node ref
    # note that this is REF or pointer to the nodes, NOT node themselves EVER !
    def __next__(self):
        if self.current_node is None:
            raise StopIteration
        
        node = self.current_node # store current node
        self.current_node = self.current_node.next # move iterator fwd by moving current node fwd
        return node
    

arr = list(map(int, input("enter your list: ").split()))

dll = DoublyLinkedList()

for i in range(len(arr)):
    dll.insert_node_at_beginning(arr[i])

for node in dll:
    # first node
    if node.pre is None:
        print(f"{node.data}", end="")
    else:
        print(f"◄──────►{node.data}", end="")