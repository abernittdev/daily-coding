# The width of each field when printing the test results.
FIELD_WIDTH = 25
# The format string to use for each table row.
TBL_ROW = "{:<5}{:{w}}{:{w}}{:{w}}{}"

def run_tests(tests, solution):

    # Print the test result table header.
    print()
    print(TBL_ROW.format(
            "#", "Case", "Actual", "Expected", "Result", w=FIELD_WIDTH
    ))
    print()

    # Run tests.
    for test in enumerate(tests):
        t = test[1]

        case = t[0]
        expected = t[1]

        case_s = str(case)
        expected_s = str(expected)

        actual = solution(case)

        actual_s = str(actual)
        result = "." if actual == expected else "Failed"


        print(TBL_ROW.format(
                test[0]+1, case_s, actual_s, expected_s, result, w=FIELD_WIDTH
        ))

    print()
