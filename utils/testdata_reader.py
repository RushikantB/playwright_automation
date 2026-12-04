
import json
from pathlib import Path


class TestDataReader:

    def __init__(self):
        self.data_path = (
            Path(__file__).resolve().parent.parent
            / "test_data"
        )

    def get_test_data(self, page_name):

        file_path = self.data_path / f"{page_name}.json"

        if not file_path.exists():
            raise FileNotFoundError(
                f"Test data file not found: {file_path}"
            )

        with open(file_path, "r") as file:
            return json.load(file)

    def get_choice(self, page_name, field_name, option_key):

        data = self.get_test_data(page_name)

        try:
            return data["choices"][field_name][option_key]
        except KeyError:
            raise KeyError(
                f"Choice not found: "
                f"{page_name} -> {field_name} -> {option_key}"
            )
