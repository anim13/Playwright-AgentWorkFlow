import pytest
from pages.products_page import ProductsPage

@pytest.mark.smoke
@pytest.mark.regression
@pytest.mark.functional
class TestPositiveLogin:
    def test_login_with_valid_standard_user(self, login_page, base_url):
        login_page.navigate()
        login_page.login("standard_user", "secret_sauce")

        products_page = ProductsPage(login_page.page, base_url)
        assert products_page.is_products_page_displayed()
        assert products_page.get_product_count() == 6

    def test_login_redirect_to_products(self, login_page):
        login_page.navigate()
        login_page.login("standard_user", "secret_sauce")
        assert "/inventory.html" in login_page.page.url
