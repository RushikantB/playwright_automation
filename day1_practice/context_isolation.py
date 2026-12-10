from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    context_1 = browser.new_context()
    context_2 = browser.new_context()

    page_1 = context_1.new_page()
    page_2 = context_2.new_page()
    page_3 = context_1.new_page()
    page_1.goto(
        "https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
    page_2.goto(
        "https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
    page_3.goto("https://www.google.com/")
    page3_title = page_3.title()
    print(f"Pages in context 1: {len(context_1.pages)}")
    print(f"Pages in context 2: {len(context_2.pages)}")
    print("Title of page 3 in context 1:", page3_title)

    context_1.close()
    context_2.close()

    browser.close()
