# -*- coding: utf-8 -*-
"""
Centralised test data. Update REGISTERED_EMAIL / REGISTERED_PASSWORD to match
a real account that already exists on the Stage environment before running
the login suite (login tests need a pre-existing account to log into).
"""

import time
import uuid

# ---- An account that must already exist on Stage for login tests to pass ----
REGISTERED_EMAIL = "rahul.sharma@example.com"
REGISTERED_PASSWORD = "Test@1234"

# ---- Generic valid data used across signup tests ----
VALID_NAME = "Rahul Sharma"
VALID_MOBILE = "9876543210"
VALID_PASSWORD = "Test@1234"


def unique_email(prefix="tichi.qa"):
    """Generates a unique email per test run so Signup tests don't collide."""
    return f"{prefix}+{uuid.uuid4().hex[:8]}@example.com"


def unique_mobile():
    """Generates a pseudo-unique 10-digit mobile number."""
    return "9" + str(int(time.time()))[-9:]


INVALID_EMAIL_FORMATS = [
    "plainaddress",
    "abc@",
    "abc@com",
    "abc@.com",
    "abc..def@example.com",
    "abc@example..com",
]

WEAK_PASSWORDS = [
    "1234",            # too short, no letters/symbols
    "password",        # no uppercase/number/symbol
    "PASSWORD123",     # no lowercase/symbol
    "Password",        # no number/symbol
]

STRONG_PASSWORD = "StrongP@ss123"

SQL_INJECTION_PAYLOAD = "' OR '1'='1' --"
XSS_PAYLOAD = "<script>alert('XSS')</script>"

LONG_STRING_300 = "A" * 300

LEADING_TRAILING_SPACE_EMAIL = f"  {REGISTERED_EMAIL}  "
