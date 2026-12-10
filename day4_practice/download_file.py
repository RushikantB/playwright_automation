from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page(accept_downloads=True)

    page.goto("https://the-internet.herokuapp.com/download")

    with page.expect_download() as download_info:
        page.locator("//a[text()='Images.txt']").click()

    download = download_info.value

    print("Downloaded File: ", download.suggested_filename)

    browser.close()
