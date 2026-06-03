import pytest
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage, CheckoutOverviewPage, OrderConfirmationPage

@pytest.mark.smoke
@pytest.mark.regression
@pytest.mark.functional
class TestCheckoutFlow:
    def test_complete_purchase_flow(self, logged_in_products_page, base_url):
        logged_in_products_page.add_product_to_cart(0)
        logged_in_products_page.open_cart()

        cart_page = CartPage(logged_in_products_page.page, base_url)
        cart_page.proceed_to_checkout()

        checkout_page = CheckoutPage(logged_in_products_page.page, base_url)
        checkout_page.fill_checkout_info("John", "Doe", "12345")
        checkout_page.click_continue()

        overview_page = CheckoutOverviewPage(logged_in_products_page.page, base_url)
        assert overview_page.is_overview_page_displayed()

        overview_page.finish_order()

        confirmation_page = OrderConfirmationPage(logged_in_products_page.page, base_url)
        assert confirmation_page.is_confirmation_page_displayed()
