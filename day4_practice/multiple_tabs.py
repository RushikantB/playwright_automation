from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()

    page.goto("https://the-internet.herokuapp.com/windows")
    print("Original page URL:", page.url)

    with context.expect_page() as new_page_info:
        page.locator("//a[text()='Click Here']").click()

    new_page = new_page_info.value
    new_page.wait_for_load_state()
    print("URL of new page:", new_page.url)
    print("Title of new page:", new_page.title())
    new_page.close()
    print("Original page is still functional")
    print("Original page URL:", page.url)
    browser.close()
