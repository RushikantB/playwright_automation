from playwright.sync_api import sync_playwright, Page
from pathlib import Path
import json
from utils.locator_reader import LocatorReader


class LoginPage:
    def __init__(self, page: Page):
        self.page = page

        json_path = Path(__file__).resolve().parent.parent / \
            "config" / "env_config.json"
        with open(json_path, "r") as file:
            self.login_data = json.load(file)

        locator_reader = LocatorReader()

        # Read the locators from JSON file:
        self.username_txt = self.page.locator(locator_reader.get_locator(
            "login_page", "username_input"))
        self.password_txt = self.page.locator(locator_reader.get_locator(
            "login_page", "password_input"))
        self.submit_btn = self.page.locator(locator_reader.get_locator(
            "login_page", "login_button"))

        # Write the xpath or locators directly here:
        # self.username = page.locator("//input[@name='username']")
        # self.password = page.locator(
        #     "//input[@name='password']")
        # self.login_button = page.locator("//button[text()=' Login ']")

    def login_test(self):
        self.page.goto(self.login_data["url"])
        print("Page Title: ", self.page.title())

        # Reading locators from page factory which are stored in JSON file
        self.username_txt.fill(self.login_data["username"])
        self.password_txt.fill(self.login_data["password"])
        self.submit_btn.click()

        # Reading locators from above page factory
        # self.username.fill(self.login_data["username"])
        # self.password.fill(self.login_data["password"])
        # self.login_button.click()

        self.page.wait_for_timeout(5000)
        assert self.page.title() == "OrangeHRM"
