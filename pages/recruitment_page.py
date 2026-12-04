from playwright.sync_api import Page
from utils.locator_reader import LocatorReader
from utils.testdata_reader import TestDataReader
from pages.base_page import BaseClass


class RecruitmentPage(BaseClass):
    def __init__(self, page: Page):
        super().__init__(page)

        locator_reader = LocatorReader()
        self.testdata_reader = TestDataReader()

        self.job_title_dd = self.page.locator(
            locator_reader.get_locator("recruitment_page", "job_title"))

    def search_candidate(self):
        self.job_title_dd.click()
        self.page.wait_for_timeout(3000)
        search = self.testdata_reader.get_choice(
            "recruitment", "job_title", "account_assistant")
        print(search)
        self.page.get_by_text(search, exact=True).click()
        self.page.wait_for_timeout(3000)
