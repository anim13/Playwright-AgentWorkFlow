import os
import pytest
from playwright.sync_api import sync_playwright, Browser, BrowserContext, Page

@pytest.fixture(scope="session")
def browser_type():
    return os.getenv("BROWSER", "chromium")

@pytest.fixture(scope="session")
def playwright_instance():
    with sync_playwright() as playwright:
        yield playwright

@pytest.fixture(scope="session")
def browser(playwright_instance, browser_type):
    if browser_type == "chromium":
        browser = playwright_instance.chromium.launch(headless=True)
    elif browser_type == "firefox":
        browser = playwright_instance.firefox.launch(headless=True)
    elif browser_type == "webkit":
        browser = playwright_instance.webkit.launch(headless=True)
    else:
        raise ValueError(f"Unknown browser: {browser_type}")
    yield browser
    browser.close()

@pytest.fixture
def context(browser):
    context = browser.new_context()
    yield context
    context.close()

@pytest.fixture
def page(context):
    page = context.new_page()
    yield page
    page.close()
