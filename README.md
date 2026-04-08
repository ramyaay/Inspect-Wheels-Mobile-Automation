# Inspect Wheels Mobile Automation

**Project Overview**
This project contains automated test scripts for the Inspect Wheels mobile application.  
It is built using Python with pytest framework to validate different functionalities of the application.

**Tech Stack**
- Python
- Pytest
- Appium

**Project Structure**
- tests/ → contains all test cases
- pages/ → page object classes for reusable methods
- utils/ → utility functions (if applicable)
- requirements.txt → project dependencies
- pytest.ini → pytest configuration
- reports/ or allure-report/ → test execution reports

**How to Run the Project**

1. Install dependencies:
   pip install -r requirements.txt

2. Execute test cases:
   pytest

3. (Optional) Run with detailed report:
   pytest --alluredir=reports

**Reports**
After execution, reports will be generated in the reports/allure-report folder.

**Author**
Ramya
