# Pytest Selenium POM Sample

Quick-start sample project using Selenium WebDriver + Pytest with a Page Object Model structure.

## Setup
1. Create a virtualenv and activate it:
   ```bash
   python -m venv venv
   source venv/bin/activate   # mac/linux
   venv\Scripts\activate    # windows
   ```
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Run tests
```bash
pytest -q
```

## Notes
- The sample test uses `https://www.rahulshettyacademy.com/loginpagePractise/`.
- For headless CI runs, set headless=True in `conftest.py` or set an env var and adapt the fixture.
- Screenshots for failed tests are saved to `screenshots/`.
# pythonauto
