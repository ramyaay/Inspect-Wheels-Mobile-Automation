# Inspect Wheels Mobile Automation

# Project Overview

This project is designed to automate testing of the Inspect Wheels mobile application.
It uses Python along with pytest and Selenium/Appium to validate mobile app functionalities and ensure application quality.

The framework is structured using the Page Object Model (POM) design pattern for better maintainability and reusability of test scripts.

# Tech Stack

* **Programming Language:** Python
* **Automation Tools:** Selenium / Appium
* **Testing Framework:** Pytest
* **Design Pattern:** Page Object Model (POM)
* **Reporting:** Allure Reports (if configured)

# Project Structure

Inspect-Wheels-Mobile-Automation/

├── tests/              # Test cases for mobile application
├── pages/              # Page Object classes
├── utils/              # Helper and utility functions
├── requirements.txt    # Project dependencies
├── pytest.ini          # Pytest configuration
├── reports/            # Test execution reports
└── allure-report/      # Allure generated reports

# Key Features

* Automated mobile application testing
* Reusable Page Object Model structure
* Pytest-based execution and assertions
* Easy-to-maintain test scripts
* Support for report generation

# How to Execute Tests

1. Install Dependencies

pip install -r requirements.txt

2. Run Test Cases

pytest

3. Generate Allure Report (Optional)

pytest --alluredir=reports
allure serve reports

# Reporting

Test execution reports are generated in the reports or allure-report folder for better analysis of results.

# Future Enhancements

* Integration with CI/CD tools (e.g., Jenkins)
* Parallel execution support
* Enhanced reporting and logging
* Cross-device/mobile testing improvements

# Author

**Ramya**
