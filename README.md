# CapstoneProjectSelenium

## Project Description
Python Selenium automation framework using Page Object Model (POM) and Pytest.

## Tools and Technologies
- Python
- Selenium
- Pytest
- OpenPyXL
- PyCharm
- Chrome and Edge browsers

## Project Structure
- `pages/` – Page Object Model classes
- `tests/` – Automation test cases
- `utilities/` – Excel utility
- `conftest.py` – Browser setup
- `requirements.txt` – Required Python packages
- `.env` – Application and browser configuration (kept locally)
- `TestData.xlsx` – Login test data (kept locally)

## Execution
Install dependencies:

```bash
pip install -r requirements.txt
```

Run the tests:

```bash
pytest -v
```

## Note
Create your own `.env` file and `TestData.xlsx` with valid Guru99 login credentials before running the tests. These files are excluded from this public repository for security.
