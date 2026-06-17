# Daily Coding Problem

## Overview

This repository contains solutions to problems presented in the book *Daily
Coding Problem* by Alex Miller and Lawrence Wu.

Each chapter in the book has a corresponding directory in this repository which
contains the solutions to the challenges presented in that chapter. For example,
all solutions to the challenges in *Chapter 1: Arrays* are placed within the
`arrays` directory.

The challenge prompt and solution are provided in each respective solution
script, and they may occasionally contain additional insights or details that
came up during the problem-solving process in the form of comments. Some
solution scripts may even contain multiple solutions.

Finally, each solution script contains a small set of test cases used to test
the solution. These sets of test cases are not meant to be comprehensive -- they
simply serve as a quick sanity check to ensure that the solution solves the
challenge from the most basic inputs plus a few edge cases. These test sets are
run using the `run_tests` function supplied in the `run_tests.py` file.

## Running the Solution Tests

In order for solution scripts to be run, they must be executed from the
project's root directory as a module so that the `run_tests` function can be
properly imported into the solution script.

This simply means that in order to run the `challenge1.py` script in the
`arrays` directory, it is necessary to first navigate to the project root
directory and then run the command `python3 -m arrays.challenge1`:

    $ python3 -m arrays.challenge1

    #    Case                     Actual                   Expected                 Result

    1    [1, 2, 3, 4, 5]          [120, 60, 40, 30, 24]    [120, 60, 40, 30, 24]    .
    2    [3, 2, 1]                [2, 3, 6]                [2, 3, 6]                .
    3    []                       []                       []                       .
    4    [1]                      []                       []                       .

Note that a result of `.` indicates that the test passed. Tests that fail are
indicated with a `FAILED` string.
