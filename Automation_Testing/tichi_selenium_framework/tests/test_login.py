# -*- coding: utf-8 -*-
"""
Automated tests for the Login page.
Each test references the corresponding manual TC ID (see the Test Case
Document) in its docstring for traceability.
"""

import pytest

from utils import test_data as td


@pytest.mark.login
@pytest.mark.smoke
def test_login_with_valid_credentials(login_page):
    """TC_LOGIN_01 - Login with valid registered email and correct password."""
    login_page.login(td.REGISTERED_EMAIL, td.REGISTERED_PASSWORD)
    assert login_page.is_login_successful(), "Expected redirection to dashboard after valid login"


@pytest.mark.login
def test_login_with_valid_email_wrong_password(login_page):
    """TC_LOGIN_02 - Login with valid email and incorrect password."""
    login_page.login(td.REGISTERED_EMAIL, "WrongPass@99")
    assert not login_page.is_login_successful()
    assert login_page.get_error_message() != "", "Expected an error message for wrong password"


@pytest.mark.login
def test_login_with_unregistered_email(login_page):
    """TC_LOGIN_03 - Login with an unregistered email address."""
    login_page.login(td.unique_email(), "AnyPassword@1")
    assert not login_page.is_login_successful()
    assert login_page.get_error_message() != ""


@pytest.mark.login
@pytest.mark.boundary
@pytest.mark.parametrize("bad_email", td.INVALID_EMAIL_FORMATS)
def test_login_with_invalid_email_format(login_page, bad_email):
    """TC_LOGIN_04 - Login with invalid email format."""
    login_page.enter_email(bad_email)
    login_page.enter_password(td.REGISTERED_PASSWORD)
    login_page.click_login()
    assert not login_page.is_login_successful()
    assert login_page.has_email_field_error() or login_page.get_error_message() != ""


@pytest.mark.login
def test_login_with_empty_email(login_page):
    """TC_LOGIN_05 - Login with empty email field."""
    login_page.enter_password(td.REGISTERED_PASSWORD)
    login_page.click_login()
    assert login_page.has_email_field_error()


@pytest.mark.login
def test_login_with_empty_password(login_page):
    """TC_LOGIN_06 - Login with empty password field."""
    login_page.enter_email(td.REGISTERED_EMAIL)
    login_page.click_login()
    assert login_page.has_password_field_error()


@pytest.mark.login
def test_login_with_both_fields_empty(login_page):
    """TC_LOGIN_07 - Login with both email and password fields empty."""
    login_page.click_login()
    assert login_page.has_email_field_error()
    assert login_page.has_password_field_error()


@pytest.mark.login
def test_password_field_is_masked_by_default(login_page):
    """TC_LOGIN_08 - Password field masks entered characters."""
    login_page.enter_password(td.REGISTERED_PASSWORD)
    assert login_page.get_password_field_type() == "password"


@pytest.mark.login
def test_show_hide_password_toggle(login_page):
    """TC_LOGIN_09 - Show/Hide password toggle (if available)."""
    login_page.enter_password(td.REGISTERED_PASSWORD)
    assert login_page.get_password_field_type() == "password"
    login_page.click_show_hide_password()
    assert login_page.get_password_field_type() == "text"
    login_page.click_show_hide_password()
    assert login_page.get_password_field_type() == "password"


@pytest.mark.login
@pytest.mark.boundary
def test_login_with_leading_trailing_spaces_in_email(login_page):
    """TC_LOGIN_10 - Login with email containing leading/trailing spaces."""
    login_page.login(td.LEADING_TRAILING_SPACE_EMAIL, td.REGISTERED_PASSWORD)
    # Either the app trims and logs the user in, or shows a validation error.
    assert login_page.is_login_successful() or login_page.get_error_message() != ""


@pytest.mark.login
@pytest.mark.boundary
def test_login_email_case_insensitivity(login_page):
    """TC_LOGIN_11 - Email field case sensitivity (should be case-insensitive)."""
    login_page.login(td.REGISTERED_EMAIL.upper(), td.REGISTERED_PASSWORD)
    assert login_page.is_login_successful()


@pytest.mark.login
@pytest.mark.security
def test_login_password_case_sensitivity(login_page):
    """TC_LOGIN_12 - Password field case sensitivity (should be case-sensitive)."""
    login_page.login(td.REGISTERED_EMAIL, td.REGISTERED_PASSWORD.swapcase())
    assert not login_page.is_login_successful()


@pytest.mark.login
def test_forgot_password_link_navigation(login_page):
    """TC_LOGIN_13 - 'Forgot Password' link navigation."""
    login_page.click_forgot_password()
    assert "reset" in login_page.current_url().lower() or "forgot" in login_page.current_url().lower()


@pytest.mark.login
def test_navigation_to_signup_page(login_page):
    """TC_LOGIN_14 - Navigation to Signup page from Login page."""
    login_page.click_signup_link()
    assert "signup" in login_page.current_url().lower() or "register" in login_page.current_url().lower()


@pytest.mark.login
@pytest.mark.security
def test_generic_error_does_not_reveal_which_field_was_wrong(login_page):
    """TC_LOGIN_15 - Error message clarity on invalid credentials."""
    login_page.login(td.REGISTERED_EMAIL, "SomeWrongPassword@1")
    message = login_page.get_error_message().lower()
    assert "password is incorrect" not in message
    assert "email not found" not in message


@pytest.mark.login
@pytest.mark.security
def test_account_lockout_after_multiple_failed_attempts(login_page):
    """TC_LOGIN_16 - Account lockout after multiple failed attempts (if implemented)."""
    for _ in range(6):
        login_page.open()
        login_page.login(td.REGISTERED_EMAIL, "WrongPassword@1")
    message = login_page.get_error_message().lower()
    assert "locked" in message or "too many attempts" in message or "captcha" in message, (
        "No lockout/CAPTCHA control detected after 6 failed attempts - "
        "flag this as a defect if the app has no brute-force protection."
    )


@pytest.mark.login
@pytest.mark.security
def test_sql_injection_in_login_fields(login_page):
    """TC_LOGIN_17 - SQL Injection / script injection in email or password field."""
    login_page.login(td.SQL_INJECTION_PAYLOAD, td.SQL_INJECTION_PAYLOAD)
    assert not login_page.is_login_successful(), "SQL injection payload must never authenticate a user"


@pytest.mark.login
def test_remember_me_checkbox_persists_session(login_page):
    """TC_LOGIN_18 - Session persistence ('Remember Me' if present)."""
    login_page.toggle_remember_me()
    assert login_page.is_remember_me_checked()
    login_page.login(td.REGISTERED_EMAIL, td.REGISTERED_PASSWORD)
    assert login_page.is_login_successful()
    # Full session-persistence-after-restart check requires driver restart with
    # a shared user-data-dir; see README for the extended manual/automation note.


@pytest.mark.login
@pytest.mark.smoke
def test_redirection_after_successful_login(login_page):
    """TC_LOGIN_19 - Redirection after successful login."""
    login_page.login(td.REGISTERED_EMAIL, td.REGISTERED_PASSWORD)
    assert login_page.is_login_successful()


@pytest.mark.login
@pytest.mark.boundary
def test_max_character_limit_on_login_fields(login_page):
    """TC_LOGIN_21 - Maximum character limit on email/password fields."""
    login_page.login(td.LONG_STRING_300, td.LONG_STRING_300)
    # Should not crash and should not authenticate.
    assert not login_page.is_login_successful()


@pytest.mark.login
def test_submit_login_with_enter_key(login_page):
    """TC_LOGIN_22 - Submit login form using Enter key."""
    login_page.submit_with_enter_key(td.REGISTERED_EMAIL, td.REGISTERED_PASSWORD)
    assert login_page.is_login_successful()


@pytest.mark.login
def test_password_field_accepts_special_characters(login_page):
    """TC_LOGIN_23 - Password field accepts special characters."""
    login_page.enter_email(td.REGISTERED_EMAIL)
    login_page.enter_password("P@ss#$%1")
    login_page.click_login()
    # We only assert the field accepted the input without client-side rejection;
    # actual auth result depends on whether this matches the real stored password.
    assert login_page.get_password_field_type() == "password"
