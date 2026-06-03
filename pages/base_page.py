from typing import List
from playwright.sync_api import Page, expect

class BasePage:
    def __init__(self, page: Page, base_url: str = "https://www.saucedemo.com"):
        self.page = page
        self.base_url = base_url

    def navigate_to(self, path: str = "") -> None:
        self.page.goto(f"{self.base_url}{path}")

    def click(self, selector: str) -> None:
        self.page.click(selector)

    def fill(self, selector: str, text: str) -> None:
        self.page.fill(selector, text)

    def get_text(self, selector: str) -> str:
        return self.page.text_content(selector) or ""

    def is_visible(self, selector: str, timeout: int = 5000) -> bool:
        try:
            self.page.locator(selector).wait_for(state="visible", timeout=timeout)
            return True
        except Exception:
            return False

    def get_element_count(self, selector: str) -> int:
        return self.page.locator(selector).count()

    def select_option(self, selector: str, value: str) -> None:
        self.page.select_option(selector, value)

    def wait_for_navigation(self) -> None:
        self.page.wait_for_load_state("networkidle")
