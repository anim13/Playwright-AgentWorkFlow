# SauceDemo Test Automation Framework

Comprehensive end-to-end test automation framework for SauceDemo using Playwright, Python, PyTest, and Allure Report.

## Setup

1. Create and activate a Python virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate   # Windows: venv\\Scripts\\activate
   ```
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   playwright install
   ```

## Running Tests

- Run all tests:
  ```bash
  pytest tests/
  ```
- Run smoke tests:
  ```bash
  pytest -m smoke
  ```
- Run a single test:
  ```bash
  pytest tests/auth/test_login_positive.py
  ```
- Run with a specific browser:
  ```bash
  BROWSER=chromium pytest tests/
  BROWSER=firefox pytest tests/
  ```
- Generate Allure report:
  ```bash
  allure serve reports/allure-results
  ```

## Project Structure

- `tests/` - Automated test cases grouped by feature
- `pages/` - Page object models
- `fixtures/` - Reusable test fixtures
- `utils/` - Utility modules and helpers
- `config/` - Test configuration files
- `.github/workflows/` - CI workflow definitions
