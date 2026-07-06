# -*- coding: utf-8 -*-
"""
Page Object for the Signup page.

IMPORTANT: same caveat as login_page.py - the locators below are
best-guess placeholders. Inspect the real /signup page in Chrome DevTools
and replace them with the actual id / name / css / xpath before running.
"""

from selenium.webdriver.common.by import By

from pages.base_page import BasePage
import config


class SignupPage(BasePage):
    # ---------------- Locators (VERIFY / UPDATE THESE) ----------------
    NAME_INPUT = (By.CSS_SELECTOR, "input#name, input[name='name']")
    EMAIL_INPUT = (By.CSS_SELECTOR, "input[type='email'], input#email, input[name='email']")
    MOBILE_INPUT = (By.CSS_SELECTOR, "input#mobile, input[name='mobile'], input[type='tel']")
    PASSWORD_INPUT = (By.CSS_SELECTOR, "input#password, input[name='password']")
    CONFIRM_PASSWORD_INPUT = (By.CSS_SELECTOR, "input#confirmPassword, input[name='confirmPassword']")
    TERMS_CHECKBOX = (By.CSS_SELECTOR, "input[type='checkbox']")
    SIGNUP_BUTTON = (By.XPATH, "//button[contains(translate(text(),'SIGNUP','signup'),'sign up') "
                                "or contains(translate(text(),'SIGNUP','signup'),'signup') "
                                "or contains(translate(text(),'REGISTER','register'),'register')]")
    LOGIN_LINK = (By.PARTIAL_LINK_TEXT, "Login")
    GENERIC_ERROR_MESSAGE = (By.CSS_SELECTOR, "[role='alert'], .error-message, .Toastify__toast--error")
    NAME_FIELD_ERROR = (By.CSS_SELECTOR, "#name-error, .name-error")
    EMAIL_FIELD_ERROR = (By.CSS_SELECTOR, "#email-error, .email-error")
    MOBILE_FIELD_ERROR = (By.CSS_SELECTOR, "#mobile-error, .mobile-error")
    PASSWORD_FIELD_ERROR = (By.CSS_SELECTOR, "#password-error, .password-error")
    CONFIRM_PASSWORD_FIELD_ERROR = (By.CSS_SELECTOR, "#confirmPassword-error, .confirm-password-error")
    SUCCESS_MARKER = (By.CSS_SELECTOR, "[data-testid='signup-success'], .signup-success, .dashboard")

    # ---------------- Navigation ----------------
    def open(self):
        self.driver.get(config.SIGNUP_URL)
        self.wait_present(self.EMAIL_INPUT)
        return self

    # ---------------- Actions ----------------
    def enter_name(self, name):
        self.type_text(self.NAME_INPUT, name)
        return self

    def enter_email(self, email):
        self.type_text(self.EMAIL_INPUT, email)
        return self

    def enter_mobile(self, mobile):
        self.type_text(self.MOBILE_INPUT, mobile)
        return self

    def enter_password(self, password):
        self.type_text(self.PASSWORD_INPUT, password)
        return self

    def enter_confirm_password(self, confirm_password):
        self.type_text(self.CONFIRM_PASSWORD_INPUT, confirm_password)
        return self

    def accept_terms(self):
        if self.is_present(self.TERMS_CHECKBOX, timeout=3):
            self.click(self.TERMS_CHECKBOX)
        return self

    def click_signup(self):
        self.click(self.SIGNUP_BUTTON)
        return self

    def sign_up(self, name, email, mobile, password, confirm_password, accept_terms=True):
        self.enter_name(name)
        self.enter_email(email)
        self.enter_mobile(mobile)
        self.enter_password(password)
        self.enter_confirm_password(confirm_password)
        if accept_terms:
            self.accept_terms()
        self.click_signup()
        return self

    def click_login_link(self):
        self.click(self.LOGIN_LINK)
        return self

    def double_click_signup(self):
        button = self.wait_clickable(self.SIGNUP_BUTTON)
        button.click()
        button.click()
        return self

    # ---------------- Assertions / getters ----------------
    def get_error_message(self):
        return self.get_text(self.GENERIC_ERROR_MESSAGE)

    def has_name_field_error(self):
        return self.is_displayed(self.NAME_FIELD_ERROR, timeout=5)

    def has_email_field_error(self):
        return self.is_displayed(self.EMAIL_FIELD_ERROR, timeout=5)

    def has_mobile_field_error(self):
        return self.is_displayed(self.MOBILE_FIELD_ERROR, timeout=5)

    def has_password_field_error(self):
        return self.is_displayed(self.PASSWORD_FIELD_ERROR, timeout=5)

    def has_confirm_password_field_error(self):
        return self.is_displayed(self.CONFIRM_PASSWORD_FIELD_ERROR, timeout=5)

    def get_password_field_type(self):
        return self.get_attribute(self.PASSWORD_INPUT, "type")

    def is_signup_successful(self):
        try:
            self.wait_url_contains("login", timeout=10)
            return True
        except Exception:
            return self.is_present(self.SUCCESS_MARKER, timeout=5)
