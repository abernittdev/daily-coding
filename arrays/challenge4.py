"""
1.4 Find number of smaller elements to the right

Given an array of integers, return a new array where each element in the new
array is the number of smaller elements to the right of that element in the
original input array.

For example, given the array [3, 4, 9, 6, 1], return [1, 1, 2, 1, 0], since:

    * There is 1 smaller element to the right of 3
    * There is 1 smaller element to the right of 4
    * There are 2 smaller elements to the right of 9
    * There is 1 smaller element to the right of 6
    * There are no smaller elements to the right of 1
"""

# Author: Alden Bernitt

from run_tests import run_tests


# This solution performs a straightforward count starting from the end of the
# array. Its running time is O(n^2).
def solution(arr):
    n = len(arr)

    counts = [0] * n # Initialize the counts array to all zeroes.
    
    # Iterate through the array, counting the number of elements to the right of
    # the current element that are smaller.
    for i in range(n - 1, -1, -1):
        for j in range(i+1, n):
            if arr[j] < arr[i]:
                counts[i] += 1

    return counts


# This solution takes advantage of that fact that an array sorted in reverse
# order will produce a count array that descends by one per element. Consider
# the following example:
#
#   array: [5, 4, 3, 2, 1] 
#   count: [4, 3, 2, 1, 0]
#
# With this in mind, observe that every movement of an element to the right of
# its position will decrease its count by one, while a movement to the left of
# its position will not change its count at all. Consider the next example,
# which is the same as the first except that its first element has been shifted
# to the right by one position:
#
#   array: [4, 5, 3, 2, 1]
#   count: [3, 3, 2, 1, 0]
#
# In particular, observe that the count for the element 5 was decreased by 1,
# while the count for the element 4 was unchanged.
#
# Note, however, there is a cavaet to this observation in that swapping two
# duplicate elements does not change their count.
def solution2(arr):
    pass


# This solution takes advantage of the observation given an array sorted in
# ascending order, moving an element from its position in this array to its
# position in the original array will result in a smaller element being present
# to the right of each index that is searched on the way to its destination.
#
# Consider the following example:
#
#   original: [3, 4, 9, 6, 1]
#   a1:       [1, 3, 4, 6, 9]
#
#   First, we'll initialize the count array to all zeroes:
#
#   count:    [0, 0, 0, 0, 0]
#
#   (Iteration 0)
#
#   Next, we'll calculate the movement necessary to shift the first element in
#   the sorted array to its position in the original array, incrementing each
#   passed index in the count array by 1. Noting that the first element (1)
#   requires four shifts to reach its spot in the original array, we increment
#   the first four elements in the count array by 1:
#
#   count:    [1, 1, 1, 1, 0]
#
#   After shifting the first element, we arrive at the following array:
#
#   a2:       [3, 4, 6, 9, 1]
#
#   Comparing this array to the original array, we see that iterations 1 and 2
#   make no changes.
#
#   (Iteration 3)
#   
#   The next movement occurs on iteration 3 for the element at index 3 in the
#   sorted array. This movement only contains a single shift, thus only the
#   count at index 3 is incremented:
#
#   count:    [1, 1, 2, 1, 0]
#
#   The new shifted array is as follows:
#
#   a3:       [3, 4, 9, 6, 1]
#
#   Iteration 4 makes no change. Since there are no further elements to inspect,
#   the algorithm completes with the count array [1, 1, 2, 1, 0].
#
#   Note that since a change in the count only occurs when elements in the
#   sorted array move forward, it is never necessary to check previous indices
#   for the matching element.
#
#   IMPORTANT This doesn't work in certain cases when duplicate elements are
#   present, such as with the array [5, 7, 2, 1, 3, 1].
def solution3(arr):
    pass


# This solution uses an auxiliary array to track elements that have already been
# seen in sorted order. Note that the insertion index of a new element is equal
# to the number of elements that have been seen that are smaller than that
# element. For example, consider the following array:
#
#   array: [3, 4, 9, 6, 1]
#
# Upon reaching the 4, the fourth element in this array (iterating from the last
# element), we have the following sorted array:
#
#   sorted: [1, 6, 9]
#
# The left-most insertion point for 4 is index 1, which is precisely the number
# of smaller elements to the right of 4. We would then insert 4 into the sorted
# array:
#
#   sorted: [1, 4, 6, 9]
#
# Thus, our algorithm involves tracking a sorted array as well as the count
# array to be used as the return value.

import bisect

def solution4(arr):
    counts = []
    arr_sorted = []    

    for x in reversed(arr):
        i = bisect.bisect_left(arr_sorted, x)
        counts.append(i)
        arr_sorted.insert(i, x)

    # The counts array needs to be reversed, since the array was being counted
    # from the back, but the counts were being appended starting from the front.
    return list(reversed(counts))


test1 = ([3, 4, 9, 6, 1], [1, 1, 2, 1, 0])
test2 = ([],[])
test3 = ([1],[0])
test4 = ([5, 4, 3, 2, 1], [4, 3, 2, 1, 0])
test5 = ([1, 2, 3, 4, 5], [0, 0, 0, 0, 0])
test6 = ([2, 1, 3, 4, 5], [1, 0, 0, 0, 0])
test7 = ([1, 2, 3, 5, 4], [0, 0, 0, 1, 0])
test8 = ([4, 5, 3, 2, 1], [3, 3, 2, 1, 0])
test9 = ([5, 4, 3, 1, 2], [4, 3, 2, 0, 0])
test10 = ([5, 5, 5, 5, 5], [0, 0, 0, 0, 0])
test11 = ([4, 5, 5, 5, 5], [0, 0, 0, 0, 0])
test12 = ([5, 5, 5, 5, 4], [1, 1, 1, 1, 0])

tests = [
    test1, test2, test3, test4, test5, test6, test7, test8, test9, test10,
    test11, test12
]

run_tests(tests, solution4)
