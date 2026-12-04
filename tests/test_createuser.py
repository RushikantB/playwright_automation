from playwright.sync_api import sync_playwright, Page
from pages.login_page import LoginPage
from pages.home_page import HomePage
from pages.admin_page import AdminPage


def test_createuser(page):
    login = LoginPage(page)
    dashborad = HomePage(page)
    adminpage = AdminPage(page)

    login.login_test()
    dashborad.click_on_admin_tab()
    adminpage.createuser_test()
