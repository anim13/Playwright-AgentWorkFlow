import os
from pathlib import Path
import yaml

class Config:
    def __init__(self):
        self.config_dir = Path(__file__).resolve().parent.parent / "config"
        self.env = os.getenv("ENVIRONMENT", "testing")
        self.load_config()

    def load_config(self):
        with open(self.config_dir / "environments.yaml") as f:
            self.env_config = yaml.safe_load(f)
        with open(self.config_dir / "browsers.yaml") as f:
            self.browser_config = yaml.safe_load(f)
        with open(self.config_dir / "test_config.yaml") as f:
            self.test_config = yaml.safe_load(f)

    def get_base_url(self):
        return self.env_config.get(self.env, {}).get("url", "https://www.saucedemo.com")

    def get_browser_config(self, browser: str):
        return self.browser_config.get(browser, {})

    def get_test_config(self, key: str, default=None):
        return self.test_config.get(key, default)

config = Config()
