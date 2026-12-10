
from openpyxl import load_workbook
from pathlib import Path


class ExcelReader:

    def __init__(self):
        self.file_path = (
            Path(__file__).resolve().parent.parent
            / "execution"
            / "Execution_Suite.xlsx"
        )

    def get_test_cases(self):

        if not self.file_path.exists():
            raise FileNotFoundError(
                f"Execution file not found: {self.file_path}"
            )

        workbook = load_workbook(
            filename=self.file_path,
            data_only=True
        )

        sheet = workbook["Execution_Suite"]

        headers = [
            cell.value for cell in sheet[1]
            if cell.value is not None
        ]

        test_cases = []

        for row in sheet.iter_rows(min_row=2, values_only=True):

            if not any(value is not None for value in row):
                continue

            test_case = {
                header: value
                for header, value in zip(headers, row)
                if header is not None
            }
            test_cases.append(test_case)

        workbook.close()

        return test_cases
