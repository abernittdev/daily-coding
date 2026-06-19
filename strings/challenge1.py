"""
2.1 Find anagram indices

Given a word w and a string s, find all indices in s which are the starting
locations of anagrams of w. For example, given w is ab and s is abxaba, return
[0, 3, 4].
"""

# Author: Alden Bernitt

from run_tests import run_tests

# All solutions are case sensitive. For example, "abc" and "bAc" are NOT
# considered anagrams of each other.
#
# Passing in an empty string for w yields undefined results.
# Passing in an empty string for s with a non-empty w yields no matches.


# NOTE We pass a tuple containing the input into each solution function. The
# first element of the tuple is the string w, and the second element of the
# tuple is the string s. This is done to simplify integration with the
# run_tests() function.

# The simplest solution is to iterate over the entire array, checking each
# substring to determine if it is an anagram. In implementing the algorithm, the
# following characteristics are considered:
#
# 1. A substring is an anagram of the original string if every character that
#   appears in the original string also appears in the substring, and vice vera.
#   In fact, this is the definition of an anagram.
#
# 2. The original string and its anagram must be exactly the same length.
#   Therefore, if the original string has length N, then only substrings of
#   length N need to be checked.
#
# 3. If a character appears in a substring that does not appear in the original
#   string, then that substring is not an anagram.
#
# 4. The order that the characters appear in, whether in the original string or
#   the substring, does not matter.
def solution(tup):
    w, s = tup

    n = len(w)

    # Create a dictionary of character counts for each character in the word.
    uniq = set(w)
    counts = { c: sum(x == c for x in w) for c in uniq }

    # The starting indices of anagrams in s
    indices = []

    # Check each substring for an anagram.
    for i in range(0, len(s)-n+1):
        remaining = counts.copy()

        for c in s[i:i+n]:
            if c not in remaining:
                # This substring contains a character that is not in the
                # original string.
                break
            else:
                remaining[c] -= 1
        else:
            # All characters in the word were present in the substring. Check to
            # make sure that all remaining counts are exactly 0.
            if (all(count == 0 for count in remaining.values())):
                indices.append(i)

    return indices


# This solution involves sorting the original string and comparing it to each
# sorted substring. If the strings are equal, then the substring is an anagram
# of the original string.
def solution2(tup):
    w, s = tup

    n = len(w)
    sorted_w = sorted(w)
    
    # The indices of the start of each anagram in s.
    indices = []

    # Check every substring in s with the same length as the word.
    for i in range(0, len(s)-n+1):
        if sorted(s[i:i+n]) == sorted_w:
            indices.append(i)

    return indices


# This solution keeps a running count of matching characters in the substring
# and the word. The algorithm iterates through the array one character at a
# time, adjusting the running count and recording the index if a match is found.
from collections import Counter, defaultdict
def solution3(tup):
    w, s = tup

    len_word = len(w)
    len_str = len(s)

    # This stores running character counts. When this dictionary is empty, an
    # anagram has been found.
    counts = defaultdict(int, Counter(w))

    # The starting indices of each anagram.
    indices = []

    # Compare the word with the first substring.
    for c in s[:len_word]:
        counts[c] -= 1
        if counts[c] == 0:
            del counts[c]

    # Append the index if an anagram was found.
    if not counts:
        indices.append(0)

    # Iterate through each substring, adjusting the running character count per
    # iteration.
    for i in range(1, len_str-len_word+1):
        past_ch = s[i-1]
        new_ch = s[i+len_word-1]

        counts[past_ch] += 1
        if counts[past_ch] == 0:
            del counts[past_ch]

        counts[new_ch] -= 1
        if counts[new_ch] == 0:
            del counts[new_ch]

        if not counts:
            indices.append(i)
    
    return indices


test1 = ("ab", "abxaba"), [0, 3, 4]
test2 = ("ab", "xaba"), [1, 2] 
test3 = ("ab", "abax"), [0, 1]
test4 = ("aaaa", "bbbb"), []
test5 = ("abc", ""), []
test6 = ("abc", "ab"), []

tests = [test1, test2, test3, test4, test5]

run_tests(tests, solution3)
