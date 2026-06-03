from typing import List
from pages.base_page import BasePage

class CartPage(BasePage):
    CART_CONTAINER = ".cart_list"
    CART_ITEM = ".cart_item"
    ITEM_NAME = ".inventory_item_name"
    ITEM_PRICE = ".inventory_item_price"
    REMOVE_BUTTON = "button[data-test*='remove']"
    CHECKOUT_BUTTON = "[data-test='checkout']"
    CONTINUE_SHOPPING_BUTTON = "[data-test='continue-shopping']"

    def is_cart_page_displayed(self) -> bool:
        return self.is_visible(self.CART_CONTAINER)

    def get_cart_item_count(self) -> int:
        return self.get_element_count(self.CART_ITEM)

    def get_cart_item_names(self) -> List[str]:
        return self.page.locator(self.ITEM_NAME).all_text_contents()

    def add_item(self, item_index: int = 0) -> "CartPage":
        self.page.locator(self.REMOVE_BUTTON).nth(item_index).click()
        return self

    def remove_item(self, item_index: int = 0) -> "CartPage":
        self.page.locator(self.REMOVE_BUTTON).nth(item_index).click()
        return self

    def proceed_to_checkout(self) -> "CartPage":
        self.click(self.CHECKOUT_BUTTON)
        self.wait_for_navigation()
        return self

    def continue_shopping(self) -> "CartPage":
        self.click(self.CONTINUE_SHOPPING_BUTTON)
        self.wait_for_navigation()
        return self
