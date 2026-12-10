from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    context1 = browser.new_context()
    context2 = browser.new_context()

    page1 = context1.new_page()
    page2 = context2.new_page()

    page1.goto(
        "https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
    page2.goto(
        "https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")

    # page1.locator("//input[@name='username']").fill("Admin")
    page1.get_by_role("input", name="username")
    page1.locator("//input[@name='password']").fill("admin123")

    page2.locator("//input[@name='username']").fill("Admin")
    # page2.get_by_role("input", name="password").fill("admin123")
    page2.locator("//input[@name='password']").fill("admin123")

    page1.locator("//button[text()=' Login ']").click()
    page2.locator("//button[text()=' Login ']").click()

    print(f"Page 1 URL : {page1.url}")
    print(f"Page 2 URL : {page2.url}")

    context1.close()

    print("Context 1 is closed")
    print("Context 2 Pages:", len(context2.pages))
    print("Context 2 URL:", page2.url)

    assert page2.is_closed() is False
    assert context2.pages[0].is_closed() is False

    print("Context 2 is still operational")

    page2.locator("//span[text()='Admin']").click()
    # page2.get_by_text("Admin").click()
    page2.wait_for_timeout(5000)

    browser.close()
