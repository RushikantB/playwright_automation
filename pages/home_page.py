from playwright.sync_api import sync_playwright, Page
import json
from utils.locator_reader import LocatorReader


class HomePage():
    def __init__(self, page: Page):
        self.page = page
        locator_reader = LocatorReader()

        self.dasboard_header = self.page.locator(
            locator_reader.get_locator("dashboard_page", "dashboard_header"))
        self.admin_tab = self.page.locator(
            locator_reader.get_locator("dashboard_page", "admin_tab"))
        self.recruitment_tab = self.page.locator(
            locator_reader.get_locator("dashboard_page", "recruitment_tab"))

    def verify_dashboard_header(self):
        return self.dasboard_header.inner_text()

    def click_on_admin_tab(self):
        self.admin_tab.click()
        self.page.wait_for_url("**/admin/viewSystemUsers")
        return self.page.url

    def clickon_recruitment_tab(self):
        self.recruitment_tab.click()
        self.page.wait_for_timeout(3000)
