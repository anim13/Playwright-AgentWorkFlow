from pages.base_page import BasePage

class CheckoutPage(BasePage):
    FIRST_NAME_INPUT = "[data-test='firstName']"
    LAST_NAME_INPUT = "[data-test='lastName']"
    ZIP_CODE_INPUT = "[data-test='postalCode']"
    CONTINUE_BUTTON = "[data-test='continue']"
    CANCEL_BUTTON = "[data-test='cancel']"
    CHECKOUT_INFO_CONTAINER = ".checkout_info_container"
    ERROR_MESSAGE = "[data-test='error']"

    def is_checkout_page_displayed(self) -> bool:
        return self.is_visible(self.CHECKOUT_INFO_CONTAINER)

    def enter_first_name(self, first_name: str) -> "CheckoutPage":
        self.fill(self.FIRST_NAME_INPUT, first_name)
        return self

    def enter_last_name(self, last_name: str) -> "CheckoutPage":
        self.fill(self.LAST_NAME_INPUT, last_name)
        return self

    def enter_zip_code(self, zip_code: str) -> "CheckoutPage":
        self.fill(self.ZIP_CODE_INPUT, zip_code)
        return self

    def fill_checkout_info(self, first_name: str, last_name: str, zip_code: str) -> "CheckoutPage":
        self.enter_first_name(first_name)
        self.enter_last_name(last_name)
        self.enter_zip_code(zip_code)
        return self

    def click_continue(self) -> "CheckoutPage":
        self.click(self.CONTINUE_BUTTON)
        self.wait_for_navigation()
        return self

    def get_error_message(self) -> str:
        return self.get_text(self.ERROR_MESSAGE)

    def is_error_displayed(self) -> bool:
        return self.is_visible(self.ERROR_MESSAGE)

class CheckoutOverviewPage(BasePage):
    OVERVIEW_CONTAINER = ".checkout_summary_container"
    ITEM_TOTAL = ".summary_subtotal_label"
    TAX = ".summary_tax_label"
    TOTAL = ".summary_total_label"
    FINISH_BUTTON = "[data-test='finish']"
    ITEM_NAME = ".inventory_item_name"
    ITEM_PRICE = ".inventory_item_price"

    def is_overview_page_displayed(self) -> bool:
        return self.is_visible(self.OVERVIEW_CONTAINER)

    def get_subtotal(self) -> str:
        return self.get_text(self.ITEM_TOTAL)

    def get_tax(self) -> str:
        return self.get_text(self.TAX)

    def get_total(self) -> str:
        return self.get_text(self.TOTAL)

    def finish_order(self) -> "CheckoutOverviewPage":
        self.click(self.FINISH_BUTTON)
        self.wait_for_navigation()
        return self

class OrderConfirmationPage(BasePage):
    ORDER_COMPLETE_CONTAINER = ".checkout_complete_container"
    CONFIRMATION_MESSAGE = ".complete-header"
    BACK_HOME_BUTTON = "[data-test='back-to-products']"

    def is_confirmation_page_displayed(self) -> bool:
        return self.is_visible(self.ORDER_COMPLETE_CONTAINER)

    def get_confirmation_message(self) -> str:
        return self.get_text(self.CONFIRMATION_MESSAGE)

    def click_back_home(self) -> "OrderConfirmationPage":
        self.click(self.BACK_HOME_BUTTON)
        self.wait_for_navigation()
        return self
