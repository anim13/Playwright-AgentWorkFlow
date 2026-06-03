import subprocess
import sys

PYTEST_ARGS = [
    "pytest",
    "tests/",
    "-v",
    "--alluredir=reports/allure-results",
]

if __name__ == "__main__":
    result = subprocess.run(PYTEST_ARGS)
    sys.exit(result.returncode)
