from utils.excel_reader import ExcelReader


class TestExecutor:

    def __init__(self):
        self.excel_reader = ExcelReader()

    def get_regression_tests(self):
        return self.excel_reader.get_test_cases()

    def get_smoke_tests(self):
        test_cases = self.excel_reader.get_test_cases()

        return [
            test_case
            for test_case in test_cases
            if str(test_case.get("Type", "")).strip().lower() == "smoke"
        ]

    def get_individual_tests(self):
        test_cases = self.excel_reader.get_test_cases()

        return [
            test_case
            for test_case in test_cases
            if str(test_case.get("Execute", "")).strip().lower() == "yes"
        ]
