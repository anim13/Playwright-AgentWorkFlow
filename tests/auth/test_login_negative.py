import pytest

@pytest.mark.regression
@pytest.mark.security
class TestNegativeLogin:
    def test_login_with_invalid_password(self, login_page):
        login_page.navigate()
        login_page.login("standard_user", "wrong_password")
        assert login_page.is_error_displayed()
        assert "do not match" in login_page.get_error_message().lower()
        assert login_page.is_login_page_displayed()

    def test_login_with_invalid_username(self, login_page):
        login_page.navigate()
        login_page.login("invalid_user", "secret_sauce")
        assert login_page.is_error_displayed()
        assert login_page.is_login_page_displayed()

    def test_login_with_locked_user(self, login_page):
        login_page.navigate()
        login_page.login("locked_out_user", "secret_sauce")
        assert login_page.is_error_displayed()
        assert "locked out" in login_page.get_error_message().lower()

    def test_login_with_empty_credentials(self, login_page):
        login_page.navigate()
        login_page.click(login_page.LOGIN_BUTTON)
        assert login_page.is_error_displayed()
