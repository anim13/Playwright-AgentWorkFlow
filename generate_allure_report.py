import subprocess
import sys

ALLURE_OUTPUT_DIR = "reports/allure-report"
ALLURE_RESULTS_DIR = "reports/allure-results"

if __name__ == "__main__":
    result = subprocess.run(["allure", "generate", ALLURE_RESULTS_DIR, "-o", ALLURE_OUTPUT_DIR, "--clean"])
    sys.exit(result.returncode)
