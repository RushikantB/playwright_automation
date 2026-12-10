from playwright.sync_api import sync_playwright, expect


class Login_HRM:

    def login_hrm(self):
        with sync_playwright() as p:
            self.browser = p.chromium.launch()
            self.context = self.browser.new_context()
            self.page = self.context.new_page()

            self.page.goto("")

            self.page.get_by_role("input", name="username")
            self.page.locator("//input[@name='password']").fill("admin123")
            self.page.locator("//button[text()=' Login ']").click()
            dashboard_heading = self.page.locator("//h6[text()='Dashboard']")
            expect(dashboard_heading).to_be_visible()
