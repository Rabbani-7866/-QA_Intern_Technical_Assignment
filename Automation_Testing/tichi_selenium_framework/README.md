# Tichi App - Selenium + Pytest Automation Framework

Automates the Login and Signup test cases from the manual Test Case Document
against `https://tichi-app-webapp-stage.web.app`.

## 1. Project structure

```
tichi_selenium_framework/
├── config.py              # base URL, timeouts, env-driven settings
├── conftest.py             # pytest fixtures: driver, login_page, signup_page
├── pytest.ini
├── requirements.txt
├── pages/
│   ├── base_page.py        # shared wait-safe Selenium actions
│   ├── login_page.py        # Login page object + locators
│   └── signup_page.py       # Signup page object + locators
├── tests/
│   ├── test_login.py        # TC_LOGIN_01 ... TC_LOGIN_23
│   └── test_signup.py       # TC_SIGNUP_01 ... TC_SIGNUP_20
└── utils/
    └── test_data.py          # shared test data & payloads
```

## 2. IMPORTANT - update the locators before running

This framework was built without live browser access to the app (it's a
JavaScript-rendered single-page app, so a plain HTTP fetch only returns an
empty HTML shell - the real form fields only exist after the page renders in
a browser). The locators in `pages/login_page.py` and `pages/signup_page.py`
are best-guess placeholders based on common patterns (`input[type='email']`,
a button whose text contains "Login", etc).

Before running the suite:

1. Open `https://tichi-app-webapp-stage.web.app/login` and `/signup` in Chrome.
2. Right-click each field/button → **Inspect** → note its `id`, `name`, or a
   stable `data-testid`/CSS class.
3. Update the `By.CSS_SELECTOR` / `By.XPATH` values at the top of each page
   object accordingly. Everything else (waits, flows, assertions) will keep
   working once the locators point at the real elements.
4. Update `REGISTERED_EMAIL` / `REGISTERED_PASSWORD` in `utils/test_data.py`
   to a real account that already exists on Stage (the login suite needs a
   pre-existing account to log into).
5. Confirm the actual routes: if `/login` and `/signup` differ, adjust
   `LOGIN_PATH` / `SIGNUP_PATH` in `config.py`.

## 3. Setup

```bash
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

Google Chrome must be installed locally. `webdriver-manager` downloads the
matching ChromeDriver automatically - no manual driver setup needed.

## 4. Running the tests

```bash
# Run everything
pytest

# Run only login tests
pytest tests/test_login.py

# Run only signup tests
pytest tests/test_signup.py

# Run by marker
pytest -m security      # SQLi / XSS / brute-force checks
pytest -m boundary      # length / whitespace / case-sensitivity checks
pytest -m smoke         # quick smoke subset

# Run headless (e.g. in CI)
TICHI_HEADLESS=true pytest
```

An HTML report is generated at `report.html` after every run
(`pytest-html`), and screenshots of failed tests are saved to `screenshots/`.

## 5. What's covered

- **Login**: valid login, wrong password, unregistered email, invalid email
  formats, empty fields, password masking + show/hide toggle, leading/
  trailing whitespace, email case-insensitivity, password case-sensitivity,
  Forgot Password / Signup navigation links, generic (non-revealing) error
  messages, brute-force lockout check, SQL injection, Remember Me, post-login
  redirection, max-length boundary input, Enter-key submit, special
  characters in password.
- **Signup**: valid signup, duplicate email, invalid email formats, empty
  mandatory fields, confirm-password mismatch, weak password rejection,
  strong password acceptance, Name field character restriction, mobile
  numeric-only validation, SQL injection, XSS in Name field, Terms &
  Conditions enforcement, post-signup redirection, Login-page navigation,
  max-length boundary input, leading/trailing whitespace, password masking,
  double-click duplicate-submission guard.

## 6. Known limitations / things that need a human or an API call

- **"Only one account created" on double-click (TC_SIGNUP_20)** and
  **"account really persisted / duplicate blocked at DB level" (TC_SIGNUP_02)**
  can't be fully proven from the UI alone — pair these with a quick backend/
  API check or DB query in CI if you want a hard guarantee.
- **Session persists after full browser restart (Remember Me, TC_LOGIN_18)**
  needs a second Selenium session reusing the same `--user-data-dir` profile
  rather than a simple fixture reset; the current test only verifies the
  checkbox and immediate login, not survival across a full restart.
- **Account lockout (TC_LOGIN_16)** assumes the app surfaces a lockout/CAPTCHA
  message; if the app has no such control, the test will intentionally fail
  with a clear message so it gets logged as a defect rather than silently
  skipped.
