import json
from pathlib import Path


class LocatorReader:
    def __init__(self):
        locator_path = (Path(__file__).resolve(
        ).parent.parent/"config"/"locators.json")

        with open(locator_path, "r") as file:
            self.locators = json.load(file)

    def get_locator(self, page_name, locator_name):
        return self.locators[page_name][locator_name]
