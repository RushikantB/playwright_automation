from playwright.sync_api import sync_playwright, Page, expect
from pages.login_page import LoginPage
from pages.home_page import HomePage


def test_dashboard(page):
    login = LoginPage(page)
    dashboard = HomePage(page)

    login.login_test()

    expect(dashboard.dasboard_header).to_have_text("Dashboard")
