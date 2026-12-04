from playwright.sync_api import Page
from playwright.sync_api import Locator


class BaseClass:
    def __init__(self, page: Page):
        self.page = page

    def click_element(self, locator: Locator):
        locator.click()

    def enter_text(self, locator: Locator, text: str):
        locator.fill(text)

    def clear_text(self, locator: Locator):
        locator.clear()

    def get_element_text(self, locator: Locator):
        return locator.inner_text()

    def get_input_value(self, locator: Locator):
        return locator.input_value()

    def select_dropdown_option_getbytext(self, dropdown, option):
        dropdown.click()
        print(self.page.locator("body").inner_text())
        self.page.get_by_text(option, exact=True).last.click()

    def select_dropdown_by_role(self, dropdown: Locator, option: str):
        dropdown.click()
        self.page.get_by_role("option", name=option, exact=True).last.click()

    def select_checkbox(self, locotor: Locator):
        locotor.check()

    def unselect_checkbox(self, locotor: Locator):
        locotor.uncheck()

    def is_element_visible(self, locator: Locator):
        return locator.is_visible()

    def is_element_enable(self, locator: Locator):
        return locator.is_enabled()

    def wait_for_element_to_visible(self, locator: Locator):
        locator.wait_for(state="visible")

    def select_native_dropdown(self, dropdown: Locator, option: str):
        dropdown.select_option(label=option)

    def hover_element(self, locator: Locator):
        locator.hover()

    def get_element_count(self, locator: Locator):
        return locator.count()

    def press_key(self, locator: Locator, key=str):
        locator.press(key)

    def wait_for_seconds(self, seconds: int = 2):
        self.page.wait_for_timeout(seconds*1000)

# =================== Full page screenshot ===================
    def take_screenshot(self, screenshot_name):
        self.page.screenshot(
            path=f"screenshots/{screenshot_name}.png",
            full_page=True
        )

# =================== Particular element screenshot ===================
    def take_element_screenshot(self, locator, screenshot_name):
        locator.screenshot(
            path=f"screenshots/{screenshot_name}.png"
        )
