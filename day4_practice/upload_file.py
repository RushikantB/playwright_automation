from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()

    page.goto("https://the-internet.herokuapp.com/upload")

    page.locator("//input[@id='file-upload']").set_input_files(
        "/Users/rushikantbhosale/Desktop/UploadCheck.pdf")
    page.wait_for_timeout(2000)
    page.locator("//input[@id='file-submit']").click()
    page.wait_for_timeout(2000)

    uploaded_file_name = page.locator(
        "//div[@id='uploaded-files']").inner_text()
    file_name = "UploadCheck.pdf"

    assert uploaded_file_name == file_name
