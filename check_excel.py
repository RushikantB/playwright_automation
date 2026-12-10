from utils.excel_reader import ExcelReader

excel_reader = ExcelReader()

test_cases = excel_reader.get_test_cases()

for test_case in test_cases:
    print(test_case)
