# NUMBER OF APPROACHES: ONE

# TC: O(n); SC: O(1)
############################################################################
'''
Algorithm explanation

'''
def binary_search():
    arr = list(map(int, input("array:").split()))
    search_me = int(input("search me:"))

    left = 0
    right = len(arr) - 1

    # iterate through original array
    while left <= right:
        mid = (left + right) // 2
        if arr[mid] == search_me: # found it
            return mid
        elif arr[mid] < search_me: # if search_me is greater than mid element, then it can only be present in right subarray
            left = mid + 1
        else:
            right = mid - 1 # if search_me is smaller than mid element, then it can only be present in left subarray

############################################################################
'''
Complexity explanation

The loop runs from 1 to n hence TC is O(n)
We are not using any extra space, we are modifying the original array in-place, hence SC is O(1)
'''
print(binary_search())
