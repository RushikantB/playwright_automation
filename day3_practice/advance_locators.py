from playwright.sync_api import sync_playwright, expect

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()

    page.goto("https://www.testmuai.com/selenium-playground/table-sort-search-demo/")
    page.wait_for_timeout(2000)

    emp_row = page.locator("//tr").filter(has_text="A. Bennett")
    get_age = emp_row.get_by_text("61").nth(0)
    print(get_age.inner_text())

    page.goto("https://www.testmuai.com/selenium-playground/select-dropdown-demo/")

    page.locator(
        "//select[@id='select-demo']").select_option(label="Sunday")

    page.wait_for_timeout(3000)
