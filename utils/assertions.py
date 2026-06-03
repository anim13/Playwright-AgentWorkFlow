from typing import Any, List

class AssertionHelper:
    @staticmethod
    def assert_list_not_empty(items: List[Any], message: str = "") -> None:
        assert len(items) > 0, message or "List should not be empty"

    @staticmethod
    def assert_list_contains(items: List[Any], item: Any, message: str = "") -> None:
        assert item in items, message or f"List should contain {item}"

    @staticmethod
    def assert_text_contains(text: str, substring: str, message: str = "") -> None:
        assert substring in text, message or f"'{text}' should contain '{substring}'"

    @staticmethod
    def assert_price_format(price: str) -> None:
        assert price.startswith("$"), "Price should start with $"
        assert len(price) > 1, "Price should have value"
