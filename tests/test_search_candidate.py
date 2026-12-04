from playwright.sync_api import sync_playwright, Page
from pages.login_page import LoginPage
from pages.home_page import HomePage
from pages.recruitment_page import RecruitmentPage


def test_createuser(page):
    login = LoginPage(page)
    dashborad = HomePage(page)
    recruitment = RecruitmentPage(page)

    login.login_test()
    dashborad.clickon_recruitment_tab()
    recruitment.search_candidate()
