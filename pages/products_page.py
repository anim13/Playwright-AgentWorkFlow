from pages.base_page import BasePage

class ProductsPage(BasePage):
    PRODUCTS_CONTAINER = ".inventory_container"
    PRODUCT_ITEM = ".inventory_item"
    PRODUCT_NAME = ".inventory_item_name"
    PRODUCT_PRICE = ".inventory_item_price"
    ADD_TO_CART_BUTTON = "button[data-test*='add-to-cart']"
    REMOVE_BUTTON = "button[data-test*='remove']"
    SORT_DROPDOWN = "[data-test='product_sort_container']"
    CART_LINK = ".shopping_cart_link"
    CART_BADGE = ".shopping_cart_badge"
    MENU_BUTTON = "#react-burger-menu-btn"
    LOGOUT_LINK = "#logout_sidebar_link"

    def is_products_page_displayed(self) -> bool:
        return self.is_visible(self.PRODUCTS_CONTAINER)

    def get_product_count(self) -> int:
        return self.get_element_count(self.PRODUCT_ITEM)

    def get_product_names(self):
        return self.page.locator(self.PRODUCT_NAME).all_text_contents()

    def get_product_prices(self):
        return self.page.locator(self.PRODUCT_PRICE).all_text_contents()

    def add_product_to_cart(self, product_index: int = 0) -> "ProductsPage":
        self.page.locator(self.ADD_TO_CART_BUTTON).nth(product_index).click()
        return self

    def open_cart(self) -> "ProductsPage":
        self.click(self.CART_LINK)
        self.wait_for_navigation()
        return self

    def get_cart_count(self) -> int:
        try:
            return int(self.get_text(self.CART_BADGE).strip())
        except Exception:
            return 0

    def logout(self) -> "ProductsPage":
        self.click(self.MENU_BUTTON)
        self.click(self.LOGOUT_LINK)
        self.wait_for_navigation()
        return self
