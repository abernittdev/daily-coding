"""
1.1 Get product of all other elements

Given an array of integers, return a new array such that each element at index i
of the new array is the product of all the numbers in the original array except
the one at i.

For example, if our input was [1, 2, 3, 4, 5], the expected output would be
[120, 60, 40, 30, 24]. If our input was [3, 2, 1], the expected output would be
[2, 3, 6].

Follow-up: What if you can't use division?
"""

# Author: Alden Bernitt

# The challenge prompt does not specify what to return in the case that the
# array contains zero or only a single element. I have opted to return an empty
# array in those cases.

from run_tests import run_tests


def solution(arr):
    n = len(arr)

    # Return an empty array if the input array only contains one element or
    # less.
    if n <= 1:
        return []

    # Initialize an array of all ones.
    result = [1] * n

    # Multiply each element by all the elements in front of it.
    for i in range(0, n-1):
        for j in range(i+1, n):
            result[i] *= arr[j]


    # Multiply each element by all the elements behind it.
    for i in range(1, n):
        for j in range(0, i):
            result[i] *= arr[j]

    return result

# Tuples of test cases of the form (input, expected_output).
test1 = ([1, 2, 3, 4, 5], [120, 60, 40, 30, 24])
test2 = ([3, 2, 1], [2, 3, 6])
test3 = ([], [])
test4 = ([1], [])

# Collect all of the tests into a list.
tests = [test1, test2, test3, test4]

run_tests(tests, solution)
