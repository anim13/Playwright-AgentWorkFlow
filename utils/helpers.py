import time
import logging
from typing import Callable, Any

logger = logging.getLogger(__name__)


def retry(max_attempts: int = 3, delay: float = 1.0):
    def decorator(func: Callable) -> Callable:
        def wrapper(*args, **kwargs):
            for attempt in range(max_attempts):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    if attempt == max_attempts - 1:
                        raise
                    logger.warning(f"Attempt {attempt + 1} failed: {e}. Retrying...")
                    time.sleep(delay)
        return wrapper
    return decorator


def wait_until(condition: Callable[[], bool], timeout: int = 5, interval: float = 0.5) -> bool:
    start = time.time()
    while time.time() - start < timeout:
        try:
            if condition():
                return True
        except Exception:
            pass
        time.sleep(interval)
    return False


def extract_price(price_text: str) -> float:
    return float(price_text.replace("$", "").strip())


def extract_number(text: str) -> int:
    numbers = ''.join(c for c in text if c.isdigit())
    return int(numbers) if numbers else 0
