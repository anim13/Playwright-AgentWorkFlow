# Test constants and reusable values
BASE_URL = "https://www.saucedemo.com"

VALID_USERS = {
    "standard_user": "secret_sauce",
    "problem_user": "secret_sauce",
    "performance_glitch_user": "secret_sauce",
}

LOCKED_USER = {
    "locked_out_user": "secret_sauce"
}

INVALID_CREDENTIALS = [
    {"username": "invalid_user", "password": "wrong_password"},
    {"username": "", "password": "secret_sauce"},
    {"username": "standard_user", "password": ""},
    {"username": "", "password": ""},
]

SQL_INJECTION_PAYLOADS = [
    "' OR '1'='1",
    "'; DROP TABLE users; --",
    "admin' --",
    "' OR 1=1 --",
]

XSS_PAYLOADS = [
    "<script>alert('XSS')</script>",
    "<img src=x onerror=alert('XSS')>",
    "javascript:alert('XSS')",
    "<svg onload=alert('XSS')>",
]

VALID_CHECKOUT_DATA = {
    "first_name": "John",
    "last_name": "Doe",
    "postal_code": "12345"
}

INVALID_CHECKOUT_DATA = {
    "empty_first_name": {"first_name": "", "last_name": "Doe", "postal_code": "12345"},
    "empty_last_name": {"first_name": "John", "last_name": "", "postal_code": "12345"},
    "empty_zip_code": {"first_name": "John", "last_name": "Doe", "postal_code": ""},
    "all_empty": {"first_name": "", "last_name": "", "postal_code": ""},
}

SORT_OPTIONS = {
    "name_asc": "az",
    "name_desc": "za",
    "price_asc": "lohi",
    "price_desc": "hilo",
}

EXPECTED_PRODUCTS = [
    "Sauce Labs Backpack",
    "Sauce Labs Bike Light",
    "Sauce Labs Bolt T-Shirt",
    "Sauce Labs Fleece Jacket",
    "Sauce Labs Onesie",
    "Test.allTheThings() T-Shirt (Red)",
]

PERFORMANCE_THRESHOLDS = {
    "page_load": 2500,
    "action_response": 500,
}
