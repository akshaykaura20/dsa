# NUMBER OF APPROACHES: TWO

from math import sqrt

# With extra space
# TC: O(n); SC: O(n)
############################################################################
'''
Algorithm explanation

1. Put first element in a new array.
2. Put two iterators, one for original array (j = 1) and one for new array (i = 0).
3. Iterate through original array,
    if current element (at j) is not equal to last element in new array (at i),
        add it in new array
        move i to next position (i++)
    if current element (at j) is equal to last element in new array (at i),
        skip
    always move j to next position (j++)
4. At the end, new array will have only unique elements.
'''
def with_extra_space():
    arr = list(map(int, input("array:").split()))

    # Learn!
    # Lists in python are contiguous memory locations that actually store pointers to actual elements, not elements themselves.
    # Elements are stored in heap and list stores pointers to those elements

    # To create new array for storing unique elements of same length as original array,
    # we use below memory-efficient syntax that
    # first creates an array containing one element (0), meaning a pointer to 0 in heap, and
    # then multiplies it by length of original array, which creates an array of same length as original array but with all elements as pointers to 0 in heap, which we will replace with unique elements of original array.
    unique = [0] * len(arr)
    # this is better than using resizable array that starts with single element and grows on append (eg unique = [arr[0]])

    # put first element in new array
    unique[0] = arr[0]
    # put two iterators, one for original array (j = 1) and one for new array (i = 0)
    i = 0
    j = 1

    # iterate through original array
    while j < len(arr):
        # if current element (at j) is not equal to last element in new array (at i),
        if arr[j] != unique[i]:
            # add it in new array
            unique.append(arr[j])
            i += 1 # move i to next position (i++)
        # if current element (at j) is equal to last element in new array (at i),
        # skip

        # always move j to next position (j++)
        j += 1
    
    # at the end, new array will have only unique elements
    print(unique)
############################################################################
'''
Complexity explanation

The loop runs from 1 to n hence TC is O(n)
The new array can have at most n elements (when all are unique) hence SC is O(n)
'''


# In-place; Without extra space
# TC: O(n); SC: O(1)
############################################################################
'''
Algorithm explanation

1. Take two iterators, one at first element (i = 0) and one at second element (j = 1).
2. Iterate through original array,
    if current element (at j) is not equal to last unique element (at i),
        move i to next position (i++)
        put current element (at j) in new position (at i)
    if current element (at j) is equal to last unique element (at i),
        skip
    always move j to next position (j++)
'''
def in_place():
    arr = list(map(int, input("array:").split()))

    # put two iterators, one at first element (i = 0) and one at second element (j = 1)
    i = 0
    j = 1

    # iterate through original array
    while j < len(arr):
        # if current element (at j) is not equal to last unique element (at i),
        if arr[j] != arr[i]:
            # move i to next position (i++) to fill the found unique element
            i += 1
            # put found unique element (at j) in new position (at i)
            arr[i] = arr[j]
        # if current element (at j) is equal to last unique element (at i),
        # skip

        # always move j to next position (j++); keep iterating through original array
        j += 1

    # print only unique elements (up to index i)
    print(arr[:i+1])
############################################################################
'''
Complexity explanation

The loop runs from 1 to n hence TC is O(n)
We are not using any extra space, we are modifying the original array in-place, hence SC is O(1)
'''