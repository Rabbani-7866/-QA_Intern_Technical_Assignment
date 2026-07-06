# -*- coding: utf-8 -*-
"""
Page Object for the Login page.

IMPORTANT:
The locators below are best-guess placeholders based on common patterns for
a login form (id="email", id="password", etc). This environment could not
render the live Tichi app's DOM (it's a JS-rendered SPA and static fetch only
returns an empty shell), so before running these tests you MUST:

    1. Open https://tichi-app-webapp-stage.web.app/login in Chrome
    2. Right-click each field/button -> Inspect
    3. Replace the locator values below with the real id / name / css / xpath

Everything else (waits, flows, assertions) will keep working once the
locators point at the real elements.
"""

from selenium.webdriver.common.by import By

from pages.base_page import BasePage
import config


class LoginPage(BasePage):
    # ---------------- Locators (VERIFY / UPDATE THESE) ----------------
    EMAIL_INPUT = (By.CSS_SELECTOR, "input[type='email'], input#email, input[name='email']")
    PASSWORD_INPUT = (By.CSS_SELECTOR, "input[type='password'], input#password, input[name='password']")
    LOGIN_BUTTON = (By.XPATH, "//button[contains(translate(text(),'LOGIN','login'),'login')]")
    REMEMBER_ME_CHECKBOX = (By.CSS_SELECTOR, "input[type='checkbox']")
    SHOW_HIDE_PASSWORD_ICON = (By.CSS_SELECTOR, ".password-toggle, [aria-label*='password visibility']")
    FORGOT_PASSWORD_LINK = (By.PARTIAL_LINK_TEXT, "Forgot")
    SIGNUP_LINK = (By.PARTIAL_LINK_TEXT, "Sign")
    GENERIC_ERROR_MESSAGE = (By.CSS_SELECTOR, "[role='alert'], .error-message, .Toastify__toast--error")
    EMAIL_FIELD_ERROR = (By.CSS_SELECTOR, "#email-error, .email-error")
    PASSWORD_FIELD_ERROR = (By.CSS_SELECTOR, "#password-error, .password-error")
    DASHBOARD_MARKER = (By.CSS_SELECTOR, "[data-testid='dashboard'], .dashboard")

    # ---------------- Navigation ----------------
    def open(self):
        self.driver.get(config.LOGIN_URL)
        self.wait_present(self.EMAIL_INPUT)
        return self

    # ---------------- Actions ----------------
    def enter_email(self, email):
        self.type_text(self.EMAIL_INPUT, email)
        return self

    def enter_password(self, password):
        self.type_text(self.PASSWORD_INPUT, password)
        return self

    def click_login(self):
        self.click(self.LOGIN_BUTTON)
        return self

    def login(self, email, password):
        self.enter_email(email)
        self.enter_password(password)
        self.click_login()
        return self

    def submit_with_enter_key(self, email, password):
        self.enter_email(email)
        self.enter_password(password)
        self.press_enter(self.PASSWORD_INPUT)
        return self

    def toggle_remember_me(self):
        self.click(self.REMEMBER_ME_CHECKBOX)
        return self

    def is_remember_me_checked(self):
        return self.get_attribute(self.REMEMBER_ME_CHECKBOX, "checked") is not None

    def click_show_hide_password(self):
        self.click(self.SHOW_HIDE_PASSWORD_ICON)
        return self

    def get_password_field_type(self):
        """Returns 'password' if masked, 'text' if visible in plain text."""
        return self.get_attribute(self.PASSWORD_INPUT, "type")

    def click_forgot_password(self):
        self.click(self.FORGOT_PASSWORD_LINK)
        return self

    def click_signup_link(self):
        self.click(self.SIGNUP_LINK)
        return self

    # ---------------- Assertions / getters ----------------
    def get_error_message(self):
        return self.get_text(self.GENERIC_ERROR_MESSAGE)

    def has_email_field_error(self):
        return self.is_displayed(self.EMAIL_FIELD_ERROR, timeout=5)

    def has_password_field_error(self):
        return self.is_displayed(self.PASSWORD_FIELD_ERROR, timeout=5)

    def is_login_successful(self):
        """
        A login is considered successful if the URL moves away from /login
        or a dashboard marker becomes visible. Update this if the app's
        post-login behaviour differs (e.g. it stays on the same URL but
        swaps content client-side).
        """
        try:
            self.wait_url_contains("dashboard", timeout=10)
            return True
        except Exception:
            return self.is_present(self.DASHBOARD_MARKER, timeout=5)
