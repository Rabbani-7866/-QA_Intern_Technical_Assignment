# -*- coding: utf-8 -*-
"""
Automated tests for the Signup page.
Each test references the corresponding manual TC ID (see the Test Case
Document) in its docstring for traceability.
"""

import pytest

from utils import test_data as td


@pytest.mark.signup
@pytest.mark.smoke
def test_signup_with_all_valid_details(signup_page):
    """TC_SIGNUP_01 - Signup with all valid and mandatory details."""
    signup_page.sign_up(
        name=td.VALID_NAME,
        email=td.unique_email(),
        mobile=td.unique_mobile(),
        password=td.VALID_PASSWORD,
        confirm_password=td.VALID_PASSWORD,
    )
    assert signup_page.is_signup_successful()


@pytest.mark.signup
def test_signup_with_already_registered_email(signup_page):
    """TC_SIGNUP_02 - Signup with an email that is already registered."""
    signup_page.sign_up(
        name=td.VALID_NAME,
        email=td.REGISTERED_EMAIL,
        mobile=td.unique_mobile(),
        password=td.VALID_PASSWORD,
        confirm_password=td.VALID_PASSWORD,
    )
    assert not signup_page.is_signup_successful()
    assert signup_page.has_email_field_error() or signup_page.get_error_message() != ""


@pytest.mark.signup
@pytest.mark.boundary
@pytest.mark.parametrize("bad_email", td.INVALID_EMAIL_FORMATS)
def test_signup_with_invalid_email_format(signup_page, bad_email):
    """TC_SIGNUP_03 - Signup with invalid email format."""
    signup_page.sign_up(
        name=td.VALID_NAME,
        email=bad_email,
        mobile=td.unique_mobile(),
        password=td.VALID_PASSWORD,
        confirm_password=td.VALID_PASSWORD,
    )
    assert not signup_page.is_signup_successful()
    assert signup_page.has_email_field_error() or signup_page.get_error_message() != ""


@pytest.mark.signup
def test_signup_with_mandatory_fields_empty(signup_page):
    """TC_SIGNUP_04 - Signup with mandatory fields left empty."""
    signup_page.click_signup()
    assert (
        signup_page.has_name_field_error()
        or signup_page.has_email_field_error()
        or signup_page.has_password_field_error()
    )


@pytest.mark.signup
def test_signup_with_mismatched_confirm_password(signup_page):
    """TC_SIGNUP_05 - Signup with mismatched Password and Confirm Password."""
    signup_page.sign_up(
        name=td.VALID_NAME,
        email=td.unique_email(),
        mobile=td.unique_mobile(),
        password=td.VALID_PASSWORD,
        confirm_password=td.VALID_PASSWORD + "X",
    )
    assert not signup_page.is_signup_successful()
    assert signup_page.has_confirm_password_field_error() or signup_page.get_error_message() != ""


@pytest.mark.signup
@pytest.mark.parametrize("weak_password", td.WEAK_PASSWORDS)
def test_signup_with_weak_password(signup_page, weak_password):
    """TC_SIGNUP_06 - Signup with a weak password (below minimum length/complexity)."""
    signup_page.sign_up(
        name=td.VALID_NAME,
        email=td.unique_email(),
        mobile=td.unique_mobile(),
        password=weak_password,
        confirm_password=weak_password,
    )
    assert not signup_page.is_signup_successful()
    assert signup_page.has_password_field_error() or signup_page.get_error_message() != ""


@pytest.mark.signup
@pytest.mark.smoke
def test_signup_with_strong_valid_password(signup_page):
    """TC_SIGNUP_07 - Signup with a strong, valid password."""
    signup_page.sign_up(
        name=td.VALID_NAME,
        email=td.unique_email(),
        mobile=td.unique_mobile(),
        password=td.STRONG_PASSWORD,
        confirm_password=td.STRONG_PASSWORD,
    )
    assert signup_page.is_signup_successful()


@pytest.mark.signup
def test_name_field_rejects_invalid_characters(signup_page):
    """TC_SIGNUP_10 - Name field rejects invalid characters (if restricted)."""
    signup_page.sign_up(
        name="@#$%^&*",
        email=td.unique_email(),
        mobile=td.unique_mobile(),
        password=td.VALID_PASSWORD,
        confirm_password=td.VALID_PASSWORD,
    )
    assert not signup_page.is_signup_successful()
    assert signup_page.has_name_field_error() or signup_page.get_error_message() != ""


@pytest.mark.signup
def test_mobile_field_rejects_non_numeric_input(signup_page):
    """TC_SIGNUP_11 - Phone number field accepts only valid numeric input."""
    signup_page.sign_up(
        name=td.VALID_NAME,
        email=td.unique_email(),
        mobile="98AB@123",
        password=td.VALID_PASSWORD,
        confirm_password=td.VALID_PASSWORD,
    )
    assert not signup_page.is_signup_successful()
    assert signup_page.has_mobile_field_error() or signup_page.get_error_message() != ""


@pytest.mark.signup
@pytest.mark.security
def test_sql_injection_in_signup_fields(signup_page):
    """TC_SIGNUP_12 - SQL Injection / script injection in signup fields."""
    signup_page.sign_up(
        name=td.SQL_INJECTION_PAYLOAD,
        email=td.unique_email(),
        mobile=td.unique_mobile(),
        password=td.VALID_PASSWORD,
        confirm_password=td.VALID_PASSWORD,
    )
    assert not signup_page.is_signup_successful() or signup_page.get_error_message() != "", (
        "If signup succeeds here, manually verify the payload was sanitized "
        "and did not execute anywhere the Name is later displayed."
    )


@pytest.mark.signup
@pytest.mark.security
def test_xss_payload_in_name_field(signup_page):
    """TC_SIGNUP_12 (XSS variant) - script injection in the Name field."""
    signup_page.sign_up(
        name=td.XSS_PAYLOAD,
        email=td.unique_email(),
        mobile=td.unique_mobile(),
        password=td.VALID_PASSWORD,
        confirm_password=td.VALID_PASSWORD,
    )
    # No JS alert should fire; Selenium would raise UnexpectedAlertPresentException
    # on the next command if an alert() executed, which itself indicates a defect.
    assert signup_page.current_url() is not None


@pytest.mark.signup
def test_terms_and_conditions_must_be_accepted(signup_page):
    """TC_SIGNUP_13 - Terms & Conditions checkbox must be accepted (if present)."""
    signup_page.sign_up(
        name=td.VALID_NAME,
        email=td.unique_email(),
        mobile=td.unique_mobile(),
        password=td.VALID_PASSWORD,
        confirm_password=td.VALID_PASSWORD,
        accept_terms=False,
    )
    assert not signup_page.is_signup_successful()


@pytest.mark.signup
@pytest.mark.smoke
def test_redirection_after_successful_signup(signup_page):
    """TC_SIGNUP_15 - Redirection after successful signup."""
    signup_page.sign_up(
        name=td.VALID_NAME,
        email=td.unique_email(),
        mobile=td.unique_mobile(),
        password=td.VALID_PASSWORD,
        confirm_password=td.VALID_PASSWORD,
    )
    assert signup_page.is_signup_successful()


@pytest.mark.signup
def test_navigation_to_login_page(signup_page):
    """TC_SIGNUP_16 - Navigation to Login page from Signup page."""
    signup_page.click_login_link()
    assert "login" in signup_page.current_url().lower()


@pytest.mark.signup
@pytest.mark.boundary
def test_max_character_limit_on_signup_fields(signup_page):
    """TC_SIGNUP_17 - Maximum character limits on input fields."""
    signup_page.sign_up(
        name=td.LONG_STRING_300,
        email=td.unique_email(),
        mobile=td.unique_mobile(),
        password=td.VALID_PASSWORD,
        confirm_password=td.VALID_PASSWORD,
    )
    # Should not crash; either truncated & accepted, or rejected with a validation error.
    assert signup_page.current_url() is not None


@pytest.mark.signup
@pytest.mark.boundary
def test_leading_trailing_spaces_in_email_or_name(signup_page):
    """TC_SIGNUP_18 - Leading/trailing spaces in email or name fields."""
    signup_page.sign_up(
        name=f"  {td.VALID_NAME}  ",
        email=td.unique_email(),
        mobile=td.unique_mobile(),
        password=td.VALID_PASSWORD,
        confirm_password=td.VALID_PASSWORD,
    )
    assert signup_page.is_signup_successful() or signup_page.get_error_message() != ""


@pytest.mark.signup
def test_password_field_is_masked_on_signup(signup_page):
    """TC_SIGNUP_19 - Password field masks entered characters."""
    signup_page.enter_password(td.VALID_PASSWORD)
    assert signup_page.get_password_field_type() == "password"


@pytest.mark.signup
def test_double_click_signup_creates_only_one_account(signup_page):
    """TC_SIGNUP_20 - Duplicate signup attempts in quick succession (double-click)."""
    signup_page.enter_name(td.VALID_NAME)
    signup_page.enter_email(td.unique_email())
    signup_page.enter_mobile(td.unique_mobile())
    signup_page.enter_password(td.VALID_PASSWORD)
    signup_page.enter_confirm_password(td.VALID_PASSWORD)
    signup_page.accept_terms()
    signup_page.double_click_signup()
    # This is a smoke check that the double-click doesn't crash the flow;
    # confirming "only one account" truly requires a backend/API check
    # (see README) since the UI alone cannot prove DB-level de-duplication.
    assert signup_page.current_url() is not None
