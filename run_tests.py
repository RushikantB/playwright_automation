import pytest
import sys

from utils.test_executor import TestExecutor


def run_tests(mode):

    executor = TestExecutor()

    if mode == "regression":
        test_cases = executor.get_regression_tests()

    elif mode == "smoke":
        test_cases = executor.get_smoke_tests()

    elif mode == "individual":
        test_cases = executor.get_individual_tests()

    else:
        raise ValueError(f"Invalid execution mode: {mode}")

    if not test_cases:
        print("No test cases found for the selected mode.")
        return

    test_names = [
        test_case["Test Name"]
        for test_case in test_cases
    ]

    pytest_args = [
        "tests",
        "-v",
        "-k",
        " or ".join(test_names)
    ]

    exit_code = pytest.main(pytest_args)

    sys.exit(exit_code)


if __name__ == "__main__":
    mode = sys.argv[1].lower()
    run_tests(mode)
