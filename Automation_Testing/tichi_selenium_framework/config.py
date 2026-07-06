# -*- coding: utf-8 -*-
"""
Central configuration for the Tichi Selenium automation framework.
Update BASE_URL / paths here if the environment changes (e.g. prod vs stage).
"""

import os

BASE_URL = os.getenv("TICHI_BASE_URL", "https://tichi-app-webapp-stage.web.app")

# NOTE: update these two paths if the app's routing differs from what is assumed here.
# Inspect the real app in a browser (View Page Source / DevTools) and correct if needed.
LOGIN_PATH = "/login"
SIGNUP_PATH = "/signup"

LOGIN_URL = BASE_URL.rstrip("/") + LOGIN_PATH
SIGNUP_URL = BASE_URL.rstrip("/") + SIGNUP_PATH

DEFAULT_TIMEOUT = 15          # seconds, used for explicit waits
PAGE_LOAD_TIMEOUT = 30        # seconds

BROWSER = os.getenv("TICHI_BROWSER", "chrome")   # chrome | firefox | edge
HEADLESS = os.getenv("TICHI_HEADLESS", "false").lower() == "true"
