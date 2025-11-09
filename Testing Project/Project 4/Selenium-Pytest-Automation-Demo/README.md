 # Selenium-Pytest-Automation-Demo

Created by Pratiksha Kaninde.

A professional QA automation demo project using **Python, Selenium, Pytest, and WebDriver Manager**.
Created as a live demo project for portfolio use.

## Tests included
- `test_login.py` : Login automation on https://practicetestautomation.com/practice-test-login/
- `test_google.py` : Open Google and verify the title
- `test_smoke.py`  : Simple smoke assertion

## Setup & Run (Windows / Windsurf / VS Code)

1. Create virtual environment and activate:
   ```bash
   python -m venv venv
   venv\Scripts\activate
   ```
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Run tests:
   ```bash
   pytest -v
   ```
4. Optional - generate HTML report:
   ```bash
   pytest --html=reports/test_report.html --self-contained-html
   ```

## Notes
- To see the browser while tests run, edit `conftest.py` and comment out the headless line.
- After successful run, upload this repo to GitHub and link it in your Upwork portfolio.
