from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()

    page.goto("https://the-internet.herokuapp.com/iframe")

    editor = page.frame_locator("//iframe[@id='mce_0_ifr']").locator("body")
    editor.click()
    editor.fill("Test.......")

    page.wait_for_timeout(2000)

    browser.close()
