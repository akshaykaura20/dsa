# LIFO: Last ele in, is first to be thrown out
# Stacks can be implemented using:
# Array
# Linked List
# This means we have to decide based on our requirements and pros of these two DS (usually mem)

class StackUsingArray:
    def __init__(self, size):
        self.top = -1
        self.size = size
        self.arr = [None] * size
    
    def __iter__(self):
        return StackUsingArrayIterator(self.arr, self.top)

    def is_full(self):
        if self.top == (self.size - 1):
            return True
        else:
            return False
    
    # TC: O(1)
    def push(self, data):
        if self.is_full():
            raise SystemError(f"Stack is full. Size: {self.size}")
        
        self.top += 1 # always increment top first
        self.arr[self.top] = data

    # TC: O(1)
    def pop(self):
        if self.top < 0:
            raise SystemError("Stack is empty")
        
        self.arr[self.top] = None
        self.top -= 1


class StackUsingArrayIterator:
    def __init__(self, stack_arr, top):
        self.stack_arr = stack_arr
        self.current_index = top

    def __iter__(self):
        return self
    
    def __next__(self):
        if self.current_index < 0:
            raise StopIteration
        
        index = self.current_index
        self.current_index -= 1
        return self.stack_arr[index]
    

class StackNode:
    def __init__(self, data):
        self.data = data
        self.next = None

class StackUsingLinkedList:
    def __init__(self):
        self.top = None # top is head of LL
    
    def __iter__(self):
        return StackUsingLinkedListIterator(self.top)

    # def is_full(self):
    #     if self.top == (self.size - 1):
    #         return True
    #     else:
    #         return False
    
    # TC: O(1)
    def push(self, data):
        # if self.is_full():
        #     raise SystemError(f"Stack is full. Size: {self.size}")

        # we add new node at beginning
        stack_node = StackNode(data)
        
        stack_node.next = self.top
        self.top = stack_node

    # TC: O(1)
    def pop(self):
        # if self.top < 0:
        #     raise SystemError("Stack is empty")
        
        # we remove the top at beginning

        if self.top is None:
            raise SystemExit ("Given LL is empty.")

        top_node = self.top
        self.top = self.top.next
        top_node.next = None
        

class StackUsingLinkedListIterator:
    def __init__(self, top):
        self.current_node = top

    def __iter__(self):
        return self
    
    def __next__(self):
        if self.current_node is None:
            raise StopIteration
        
        node = self.current_node
        self.current_node = self.current_node.next
        return node


############################################################
arr = list(map(int, input("enter your list: ").split()))
# stack = StackUsingArray(len(arr))

# for i in range(len(arr)):
#     stack.push(arr[i])

# print("Elements in array based stack: ")
# for ele in stack:
#     print(ele)

# num_of_ele_to_pop = int(input("Enter num of ele to pop: "))
# for i in range(num_of_ele_to_pop):
#     stack.pop()
# print(f"Elements after {num_of_ele_to_pop} pops in array based stack: ")
# for ele in stack:
#     print(ele)

stack = StackUsingLinkedList()

for i in range(len(arr)):
    stack.push(arr[i])

print("Elements in LL based stack: ")
for ele in stack:
    print(ele.data)

num_of_ele_to_pop = int(input("Enter num of ele to pop: "))
for i in range(num_of_ele_to_pop):
    stack.pop()
print(f"Elements after {num_of_ele_to_pop} pops in LL based stack: ")
for ele in stack:
    print(ele.data)

