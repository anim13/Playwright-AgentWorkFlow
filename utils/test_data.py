from typing import List, Dict, Any

class TestDataGenerator:
    @staticmethod
    def get_valid_credentials() -> Dict[str, str]:
        return {"username": "standard_user", "password": "secret_sauce"}

    @staticmethod
    def get_invalid_credentials() -> List[Dict[str, str]]:
        return [
            {"username": "invalid", "password": "wrong"},
            {"username": "", "password": "secret_sauce"},
            {"username": "standard_user", "password": ""},
            {"username": "", "password": ""},
        ]

    @staticmethod
    def get_valid_checkout_data() -> Dict[str, str]:
        return {"first_name": "John", "last_name": "Doe", "postal_code": "12345"}

    @staticmethod
    def get_invalid_checkout_data() -> List[Dict[str, Any]]:
        return [
            {"first_name": "", "last_name": "Doe", "postal_code": "12345"},
            {"first_name": "John", "last_name": "", "postal_code": "12345"},
            {"first_name": "John", "last_name": "Doe", "postal_code": ""},
        ]
