import pytest

@pytest.mark.smoke
@pytest.mark.regression
@pytest.mark.functional
class TestProductDisplay:
    def test_display_all_products(self, logged_in_products_page):
        assert logged_in_products_page.get_product_count() == 6

    def test_product_prices_display(self, logged_in_products_page):
        prices = logged_in_products_page.get_product_prices()
        assert len(prices) == 6
        assert all(price.startswith("$") for price in prices)

    def test_add_to_cart_buttons_present(self, logged_in_products_page):
        count = logged_in_products_page.page.locator(logged_in_products_page.ADD_TO_CART_BUTTON).count()
        assert count == 6
