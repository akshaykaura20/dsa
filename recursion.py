# Recursion is when we call the same func to solve a smaller part of the problem
# until a base condition returns a value
# 
# TC: O(n) as n calls to itself; SC: O(n) as n fn calls in call stack

# Recursion vs loop in a Tail flow
# What is a tail flow? When there are no further statements after recursive func call

# SC: O(n) as there will be n calls to this func in call stack
# so the stack would be of n size
def tail(data):
    if data < 1:
        return data
    print(data)
    tail(data - 1)
    # no more statements in this fn after this - TAIL

tail(5)

# compare this to a for loop where SC: O(1) because no 1 func call and
# same data is changed (data -= 1)

# so when exactly to use recursion?
# Use recursion when the problem definition is recursive.

# If the problem naturally breaks into: "Solve smaller version of same problem"
#   Recursion fits.
# If it's just: "Repeat something N times"
#   Use loop.