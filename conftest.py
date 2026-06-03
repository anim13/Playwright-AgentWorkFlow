import os
from pathlib import Path

import pytest
from dotenv import load_dotenv

pytest_plugins = [
    "fixtures.browser_fixtures",
    "fixtures.auth_fixtures",
]

# Load environment variables
load_dotenv()

# Create artifact directories if missing
Path("reports/allure-results").mkdir(parents=True, exist_ok=True)
Path("reports/screenshots").mkdir(parents=True, exist_ok=True)
Path("logs").mkdir(parents=True, exist_ok=True)

@pytest.fixture(scope="session")
def base_url():
    return os.getenv("BASE_URL", "https://www.saucedemo.com")

@pytest.fixture(scope="session")
def headless():
    return os.getenv("HEADLESS", "true").lower() == "true"

@pytest.fixture(autouse=True)
def clear_cookies(request):
    yield
    if hasattr(request, "node") and hasattr(request.node, "funcargs"):
        page = request.node.funcargs.get("page")
        if page:
            page.context.clear_cookies()

@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()
    if rep.failed and hasattr(item, "funcargs") and "page" in item.funcargs:
        page = item.funcargs["page"]
        screenshot_dir = Path("reports/screenshots")
        screenshot_dir.mkdir(parents=True, exist_ok=True)
        screenshot_path = screenshot_dir / f"{item.name}_failure.png"
        try:
            page.screenshot(path=str(screenshot_path))
        except Exception:
            pass
