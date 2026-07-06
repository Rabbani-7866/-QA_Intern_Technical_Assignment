# -*- coding: utf-8 -*-
"""
Shared pytest fixtures for the Tichi Selenium suite.
"""

import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager

import config
from pages.login_page import LoginPage
from pages.signup_page import SignupPage


def _build_chrome_driver():
    options = ChromeOptions()
    if config.HEADLESS:
        options.add_argument("--headless=new")
    options.add_argument("--start-maximized")
    options.add_argument("--disable-notifications")
    options.add_argument("--window-size=1920,1080")
    service = ChromeService(ChromeDriverManager().install())
    return webdriver.Chrome(service=service, options=options)


@pytest.fixture
def driver():
    """Yields a fresh browser instance for every test function."""
    drv = _build_chrome_driver()
    drv.set_page_load_timeout(config.PAGE_LOAD_TIMEOUT)
    yield drv
    drv.quit()

@pytest.fixture
def login_page(driver):
    page = LoginPage(driver)
    page.open()
    return page


@pytest.fixture
def signup_page(driver):
    page = SignupPage(driver)
    page.open()
    return page


@pytest.fixture(autouse=True)
def _attach_screenshot_on_failure(request, driver=None):
    """
    Saves a screenshot next to the HTML report whenever a test fails.
    Relies on the 'driver' fixture being used by the test; safe to ignore otherwise.
    """
    yield
    if request.node.rep_call.failed if hasattr(request.node, "rep_call") else False:
        drv = request.node.funcargs.get("driver")
        if drv is not None:
            import os
            os.makedirs("screenshots", exist_ok=True)
            drv.save_screenshot(f"screenshots/{request.node.name}.png")


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Makes the test outcome available to fixtures (used above)."""
    outcome = yield
    rep = outcome.get_result()
    setattr(item, "rep_" + rep.when, rep)
