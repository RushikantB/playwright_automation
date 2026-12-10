from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()

    page.goto("https://the-internet.herokuapp.com/javascript_alerts")

    # page.on("dialog", lambda dialog: dialog.accept())
    # page.on("dialog", lambda dialog: dialog.dismiss())
    page.on("dialog", lambda dialog: dialog.accept("Rushikant Bhosale"))
    page.locator("//button[text()='Click for JS Prompt']").click()
    page.wait_for_timeout(3000)
    popup_text = page.locator("//p[@id='result']").inner_text()
    print(popup_text)
    browser.close()
