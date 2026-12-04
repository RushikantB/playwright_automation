import pytest
from typing import Generator
import json
from pathlib import Path
from datetime import datetime
import re


from playwright.sync_api import (
    sync_playwright,
    Browser,
    BrowserContext,
    Page
)


@pytest.fixture(scope="session")
def config():
    config_path = Path(__file__).resolve().parent / \
        "config" / "env_config.json"

    with open(config_path, "r") as file:
        return json.load(file)


@pytest.fixture(scope="session")
def playwright():
    with sync_playwright() as p:
        yield p


@pytest.fixture(scope="session")
def browser_type(playwright, config):
    browser_name = config["browser"].lower()

    if browser_name == "chromium":
        return playwright.chromium
    elif browser_name == "chrome":
        return playwright.chromium
    elif browser_name == "edge":
        return playwright.chromium
    elif browser_name == "safari":
        return playwright.webkit
    else:
        raise pytest.UsageError(
            f"Unsupported browser: {browser_name}"
        )


@pytest.fixture(scope="session")
def browser(browser_type, config):
    browser_name = config["browser"].lower()
    headless = config.get("headless", False)

    if browser_name == "chrome":
        browser = browser_type.launch(channel="chrome", headless=headless)
    elif browser_name == "edge":
        browser = browser_type.launch(channel="msedge", headless=headless)
    else:
        browser = browser_type.launch(headless=headless)
    yield browser
    browser.close()


@pytest.fixture
def context(browser: Browser, config):
    context = browser.new_context(
        viewport=config.get("viewport", {"width": 1920, "height": 1080})
    )
    yield context
    context.close()


@pytest.fixture
def page(context: BrowserContext) -> Generator[Page, None, None]:
    page = context.new_page()
    yield page
    page.close()


# ====================== Screenshot directory for each test execution ======================
SCREENSHOT_RUN_DIR = None


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):

    global SCREENSHOT_RUN_DIR

    outcome = yield
    report = outcome.get_result()

    if report.when == "call" and report.failed:

        # Create timestamp folder only when first failure occurs
        if SCREENSHOT_RUN_DIR is None:

            timestamp = datetime.now().strftime(
                "%d-%b-%Y_%I-%M-%S-%p"
            )

            SCREENSHOT_RUN_DIR = (
                Path("screenshots") / timestamp
            )

            SCREENSHOT_RUN_DIR.mkdir(
                parents=True,
                exist_ok=False
            )

        page = item.funcargs.get("page")

        if page:

            test_name = re.sub(
                r'[^\w.-]',
                "_",
                item.name
            )

            test_folder = SCREENSHOT_RUN_DIR / test_name
            test_folder.mkdir(
                parents=True,
                exist_ok=False
            )

            screenshot_path = test_folder / f"{test_name}.png"

            page.screenshot(
                path=str(screenshot_path),
                full_page=True
            )

            print(f"\nScreenshot saved at: {screenshot_path}")
