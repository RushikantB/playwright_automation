from playwright.sync_api import Page
from utils.locator_reader import LocatorReader
from utils.testdata_reader import TestDataReader
from pages.base_page import BaseClass


class AdminPage(BaseClass):
    def __init__(self, page: Page):
        super().__init__(page)

        locator_reader = LocatorReader()
        self.testdata_reader = TestDataReader()

        self.adduser_button = self.page.locator(
            locator_reader.get_locator("admin_page", "adduser_button"))
        self.user_role_dropdown = self.page.locator(
            locator_reader.get_locator("admin_page", "urole_dropdown"))
        self.status_dropdown = self.page.locator(
            locator_reader.get_locator("admin_page", "status_dropdown"))

    def createuser_test(self):

        self.click_element(self.adduser_button)
        # self.adduser_button.click()
        self.wait_for_seconds()
        self.user_role_dropdown.click()
        self.wait_for_seconds()

        role = self.testdata_reader.get_choice(
            "admin", "user_role", "admin_role")
        # self.select_dropdown_option_getbytext(
        #     self.user_role_dropdown, role)
        print("Role read from JSON:", role)
        self.page.get_by_text(role, exact=True).last.click()
        self.wait_for_seconds()
