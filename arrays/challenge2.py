"""
1.2 Locate smallest window to be sorted

Given an array of integers that are out of order, determine the bounds of the
smallest window that must be sorted in order for the entire array to be sorted.
For example, given [3, 7, 5, 6, 9], you should return (1, 3).
"""

# Author: Alden Bernitt

# The challenge does not specify what to return in the case that the input array
# is already sorted (NOTE: an empty array is trivially sorted). In these cases,
# I've opted to return the empty tuple (,).

from run_tests import run_tests


def solution(arr):
    n = len(arr)

    # Return an empty tuple if the array only contains less than two elements.
    if n < 2:
        return ()

    # The smallest window that must be sorted.
    lower, upper = None, None

    # Find the first out-of-order element.
    for i in range(1, n):
        # Check for an out-of-order element.
        if arr[i] < arr[i-1]:
            # Mark this as the upper bound of the window.
            upper = i

            # Find the lower bound of the window.
            lower = i - 1
            while lower > 0 and arr[i] < arr[lower-1]:
                lower -= 1
            break

    # Return an empty tuple if the array is already sorted.
    if lower == upper:
        return ()

    # At this point, we know that...
    # 1. The array arr is not in sorted order.
    # 2. The subarray arr[:upper] is in sorted order.
    # 3. The element arr[upper] is the smallest out-of-order element that we've
    #   found.
    # 4. The element arr[upper] is greater than all elements in the subarray
    #   arr[:lower].

    # Find the lower bound of the window, keeping points 3 and 4 as the loop
    # invariant.
    for i in range(upper+1, n):
        # Check for an even smaller element.
        if arr[i] < arr[upper]:
            upper = i

            # Find the new lower bound
            while lower > 0 and arr[i] < arr[lower-1]:
                lower -= 1

    # Find the upper bound of the window.
    #
    # Note that all elements in arr[:lower] can be ignored, since arr[lower] is
    # greater than each of those elements.
    #
    # Compare each element within the window to each element above of the
    # window.
    for i in range(lower, upper+1):
        for j in range(upper+1, n):
            if arr[i] > arr[j]:
                upper = j

    return lower, upper


# This is a better and clearer solution than the first one.
def solution2(arr):
    n = len(arr)

    if n < 2:
        return ()

    # The bounds of the smallest window that needs to be sorted.
    lower, upper = None, None
    
    # The largest element that has been encountered.
    largest = arr[0]

    # Find the upper bound of the window.
    for i in range(1, n):
        if arr[i] > largest:
            largest = arr[i]
        # If the current element is smaller than the largest element that we
        # have seen so far, then the largest element must be moved to at least
        # this index in order for the array for be sorted, making this the upper
        # bound thus far.
        elif arr[i] < largest:
            upper = i

    # Check if the array is already sorted.
    if lower == upper:
        # The array is already sorted.
        return ()

    # The smallest element that has been encountered.
    smallest = arr[n-1]

    # Find the lower bound of the window.
    for i in reversed(range(0, n-1)):
        if arr[i] < smallest:
            smallest = arr[i]
        # If the current element is larger than the smallest element that we
        # have seen so far, then the smallest element must be moved to at least
        # this index in order for the array to be sorted, making this the lower
        # bound thus far.
        elif arr[i] > smallest:
            lower = i

    return lower, upper



# Create some basic test cases of the form (case, expected_result).
test1 = ([3, 7, 5, 6, 9], (1,3))
test2 = ([], ())
test3 = ([1], ())
test4 = ([1, 2], ())
test5 = ([1, 2, 3, 4, 5], ())
test6 = ([2, 1], (0,1))
test7 = ([5, 4, 3, 1, 2], (0,4))
test8 = ([1, 2, 3, 5, 4], (3,4))
test9 = ([2, 1, 3, 4, 5], (0,1))
test10 = ([1, 5, 2, 3, 4], (1,4))
test11 = ([3, 4, 5, 1, 2], (0,4))
test12 = ([5, 4, 3, 2, 1], (0,4))
test13 = ([1, 2, 5, 4, 3], (2,4))

tests = [
    test1, test2, test3, test4, test5, test6, test7, test8, test9, test10,
    test11, test12, test13
]

run_tests(tests, solution2)
