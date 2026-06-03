import pytest
from pages.login_page import LoginPage
from pages.products_page import ProductsPage

@pytest.fixture
def login_page(page, base_url):
    return LoginPage(page, base_url)

@pytest.fixture
def authenticated_user(page, base_url):
    login_page = LoginPage(page, base_url)
    login_page.navigate()
    login_page.login("standard_user", "secret_sauce")
    return page

@pytest.fixture
def logged_in_products_page(authenticated_user, base_url):
    return ProductsPage(authenticated_user, base_url)
