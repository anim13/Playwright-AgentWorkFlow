import pytest
from pages.cart_page import CartPage

@pytest.mark.smoke
@pytest.mark.regression
@pytest.mark.functional
class TestAddToCart:
    def test_add_single_product_to_cart(self, logged_in_products_page, base_url):
        logged_in_products_page.add_product_to_cart(0)
        assert logged_in_products_page.get_cart_count() == 1

    def test_added_product_in_cart(self, logged_in_products_page, base_url):
        logged_in_products_page.add_product_to_cart(0)
        logged_in_products_page.open_cart()

        cart_page = CartPage(logged_in_products_page.page, base_url)
        assert cart_page.get_cart_item_count() == 1
