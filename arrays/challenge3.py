"""
1.3 Calculate maximum subarray sum

Given an array of numbers, find the maximum sum of any contiguous subarray of
the array. For example, given the array [34, -50, 42, 14, -5, 86], the maximum
sum would be 137, since we would take elements 42, 14, -5, and 86. Given the
array [-5, -1, -8, -9], the maximum would be 0, since we wold choose not to take
any elements.

Do this in O(n) time.

Follow-up: What if the elements can wrap around? For example, given [8, -1, 3,
4], return 15, as we would choose the numbers 3, 4, and 8, where the 8 is
obtained from wrapped around.
"""

# Author: Alden Bernitt

from run_tests import run_tests

# This solution applies the following reasoning:
#
# 1. The subarray composing the sum will never begin or end on a negative value,
#   since omitting that value would result in a greater sum.
#
# 2. It is always beneficial to take the longest sequence of positive numbers
#   possible. As a corollary, if S = [x1, ..., xk] is a subarray consisting of
#   all positive numbers, and we decide to choose to add any one element of S to
#   our sum, then it is beneficial to add all elements of S to our sum.
#
# 3. The only scenario where it is beneficial to add a sequence of negative
#   numbers to the sum is when doing so "bridges the gap" between two sequences
#   of positive numbers such that the final sum of the positive and negative
#   numbers is greater than either of the positive sums individually.
#   Symbolically, we would say that summing the sequence
#   A = [p1,...,pi,n1,...,nm,pj,...,pk], where each p is positive and each n is
#   negative, is only beneficial when:
#
#       sum(A) > sum(p1,...,pi) AND sum(A) > sum(pj,...,pk)
#
#       or equivalently,
#
#       sum(p1,...,pi,n1,...,nm) > 0 AND sum(n1,...,nm,pj,...pk) > 0
#
#       or even,
#
#       sum(p1,...,pi) > -sum(n1,...,nm) AND sum(pj,...,pk) > -sum(n1,...,nm)
#
#   As a corollary, if S = [n1,...,nm] is a subarray containing all negative
#   numbers, we would only add any one member of S to our sum in a scenario
#   where we need to add all members of S to our sum.
#
# With these three principles in mind, the outline of our algorithm is as
# follows:
#
# 1. Combine sequences of elements of the same sign into a single element.
#
#       (example) [1, 2, -3, -4, 5, 6] -> [3, -7, 11]
#
# 2. Combine elements on the ends of the array if they are of the same sign.
#       If this is the case, keep a copy both arrays: the one with the first
#       element added to the last, and the one with the last element added to
#       the first. (See the footnote* at the bottom for the rationale behind
#       this).
#
#       (example) [3, -7, 11] -> [14, -7] or [-7, 14]
#
# 3. Initialize the running sum to zero.
#
# 4. Initialize the "bridge" value to zero. The bridge value keeps track of the
#       last encountered negative number. This is required to calculate whether
#       it is beneficial to combine two postive values across a negative value
#       (i.e. where the negative value is referred to as the "bridge").
#
# 5. Check the first element of the array. If it is positive, assign it to the
#       running sum. If it is negative, assign it to the bridge. In either case,
#       proceed to the next element.
#
# 6. Iterate through all remaining elements in the array.
#       a. If the element is positive and both it and the running sum are
#           greater than the absolute value of the bridge, add the element and
#           the bridge to the running sum. If this is not the case, then assign
#           this element to the running sum.
#       b. If the element is non-positive, set assign it to the bridge.
#
# 7. Once all iterations are complete, go to step 8 if two arrays were created
#       in step 2, otherwise go to step 9.
#
# 8. Store the running sum and repeat steps 3 through 6, this time using the
#       second array. Store this running sum separately from the first.
#
# 9. Return the running sum. If a second running sum was calculated as a result
#       of step 8, return the greater of the two.
#
# * To understand why it is sometimes necessary to produce two arrays, consider
#       the array [10, -2, 10, -1, 10]. If this array is combined back-to-front,
#       we get the array [20, -2, 10, -1], which will produce a running sum of
#       28. However, if this array is combined front-to-back, we get the array
#       [-2, 10, -1, 20], which will produce a running sum of 29 -- a different
#       result. Thus, it is necessary to check BOTH arrays when wrapping is
#       allowed.


# This function implements steps 3 through 6 of the algorithm outlined above.
# Assume that the input array has at least one element.
def calculate_sum(arr):

    # Step 3
    running_sum = 0

    # Step 4
    bridge = 0

    # Step 5
    if arr[0] < 0:
        bridge = arr[0]
    else:
        running_sum = arr[0]

    # Step 6
    for val in arr[1:]:
        # Step 6.a
        if val > 0:
            if running_sum > -bridge and val > -bridge:
                running_sum += bridge + val
            else:
                running_sum = val
        # Step 6.b
        else:
            bridge = val

    return running_sum


def solution(arr):
    n = len(arr)

    if n < 1:
        return 0

    ### Step 1
    
    # The array holding the combined values.
    nums = [arr[0]]
    # The current index into the combined-values array.
    i = 0
    for val in arr[1:]:
        # The signs are opposite if the product is negative.
        if val * nums[i] > 0:
            nums[i] += val
        else:
            # Add a new entry into the combined-values array. 
            nums.append(val)
            i += 1

    ### Step 2

    # The second combined-values array (if necessary)
    nums2 = None

    # Do the array ends need to be combined?
    if len(nums) > 1 and nums[0] * nums[-1] > 0:
        # Create a copy of the combined-values array.
        nums2 = nums[:]

        # Combine back-to-front.
        nums[0] += nums[-1]
        # Remove the element at the end of the array.
        nums = nums[:-1]

        # Combine front-to-back
        nums2[-1] += nums2[0]
        # Remove the element at the front of the array.
        nums2 = nums2[1:]

    ### Steps 3-8

    running_sum = calculate_sum(nums)
    running_sum2 = 0 if nums2 is None else calculate_sum(nums2)

    ### Step 9

    # Return the greater of the sums.
    return running_sum if running_sum > running_sum2 else running_sum2


# Kadane's algorithm.
#
# This algorithm uses two variables to track its data. The first variable tracks
# the maximum subarray sum that has been seen up to the current index. The
# second variable tracks the maximum subarray sum that has been seen so up to
# that index. The idea is that at a given index, it will either be more
# beneficial to add that element to the running sum, or start a new sum starting
# from that index. Since we always have the option to refuse all elements in the
# array, the minimum possible sum is 0, so we start by initializing both
# variables to 0.
#
# To understand how the algorithm works, consider the following scenarios:
#
#   Scenario 1: [5, -2, 4]
#
#   1. Starting from the first element, we compare check its sum with the running
#   total. This sum is 0+5=5, which is greater than the current running sum, so
#   the running sum is replaced with 5. This value is then compared with the
#   maximum sum seen thus far (currently 0). Since 5 > 0, the maximum sum is set
#   to 5.
#
#   2. Moving to the next element (-2), we compute the sum of the running sum
#   with this element, -2+5=3. The value of adding this value to the subarray
#   sum (3) is greater than the value of starting a new sum at this index (-2).
#   Thus, the running sum is set to 3. Since this subarray is not greater than
#   the maximum sum seen so far, we do not update the maximum sum.
#
#   3. Moving to the next element (4), we computer the sum 3+4=7. Since this sum
#   is greater than the value of starting a new subarray sum at this index (i.e.
#   7 > 3), we choose to add this element to the running sum, rather than
#   starting a new sum. Since this sum is greater than the maximum sum seen so
#   far, we update the maximum sum to be 7 as well.
#
#   This terminates the algorithm, and we are left with a correct maximum
#   subarray sum of 7.
#
#   Scenario 2: [-1, -2]
#
#   1. Starting with the first element, it is more beneficial to reject this
#   element than to add it to the running sum. Both the running sum and the
#   maximum sum remain at 0.
#
#   2. A similar result occurs with the second element. It is rejected and both
#   sums remain at 0.
#
#   This terminates the algorithm with a correct maximum subarray sum of 0.
#
#   Scenario 3: [1, -2, 3]
#
#   1. Starting with the first element, both the running sum and maximum sum is
#   set 1.
#
#   2. On the second element, we compute the running sum as -1. This running sum
#   is less than the maximum sum seen so far, so the maximum sum is left
#   unchanged.
#
#   3. On the third element, since 3 is greater than the sum of the current
#   element plus the running sum (i.e. 3 + -1 = 2), the running sum is taken as
#   3. Since this running sum is greater than the maximum sum (i.e. 3  > 1), the
#   maximum sum is updated to be 3.
#
#   This terminates the algorithm with a correct maximum subarray sum of 3.
def kadane(arr):
    running_sum = 0
    max_sum = 0
    for x in arr:
        running_sum = max(x, x + running_sum)
        max_sum = max(running_sum, max_sum)
    return max_sum


# Kadane's algorithm for finding the most negative subarray sum.
def kadane_neg(arr):
    running_sum = 0
    min_sum = 0
    for x in arr:
        running_sum = min(x, x + running_sum)
        min_sum = min(running_sum, min_sum)
    return min_sum


# To calculate the maximum subarray sum where wrapping is allowed, we observe
# that the maximum subarray will either be wrapped or not. In the case that it
# is not wrapped, Kadane's algorithm is sufficient to calculate this value. In
# the case that it is wrapped, we may note that this is equivalent to removing
# the most negative (i.e. the negative maximum) subarray sum from the total sum
# of the array. Thus, to calculate the maximum subarray sum where wrapping is
# allowed, we calculate the max subarray sum (the maximum sum without wrapping),
# and the total array sum minus the minimum (most negative) subarray sum (this
# is the maximum sum that also wraps). The overall maximum sum, then, is the
# maximum of these two values.
def solution2(arr):
    unwrapped_max = kadane(arr)
    wrapped_max = sum(arr) - kadane_neg(arr)
    return max(unwrapped_max, wrapped_max)


test1 = ([34, -50, 42, 14, -5, 86], 171)
test2 = ([-5, -1, -8, -9], 0)
test3 = ([8, -1, 3, 4], 15)
test4 = ([], 0)
test5 = ([69], 69)
test6 = ([-69], 0)
test7 = ([1, 2, 3, 4, 5], 15)
test8 = ([15, -10, 11], 26)
test9 = ([15, -11, 11], 26)
test10 = ([15, -12, 11], 26)
test11 = ([11, -10, 15], 26)
test12 = ([11, -11, 15], 26)
test13 = ([11, -12, 15], 26)
test14 = ([-1, 2, -3], 2)
test15 = ([-3, 2, -1], 2)
test16 = ([-1, 2, -1], 2)
test17 = ([-3, 2, -3], 2)
test18 = ([5, -1, -1, -1, 4], 9)

tests = [
    test1, test2, test3, test4, test5, test6, test7, test8, test9, test10,
    test11, test12, test13, test14, test15, test16, test17, test18
]

run_tests(tests, solution2)
