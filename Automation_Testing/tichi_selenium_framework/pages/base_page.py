# -*- coding: utf-8 -*-
"""
BasePage: common, wait-safe Selenium helpers shared by every Page Object.
Keeping these in one place means every page interacts with the browser
the same way, and timeouts/retries only need to be tuned in one file.
"""

from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
from selenium.common.exceptions import TimeoutException, NoSuchElementException

import config


class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.timeout = config.DEFAULT_TIMEOUT

    # ---------- waits ----------
    def _wait(self, timeout=None):
        return WebDriverWait(self.driver, timeout or self.timeout)

    def wait_visible(self, locator, timeout=None):
        return self._wait(timeout).until(EC.visibility_of_element_located(locator))

    def wait_clickable(self, locator, timeout=None):
        return self._wait(timeout).until(EC.element_to_be_clickable(locator))

    def wait_present(self, locator, timeout=None):
        return self._wait(timeout).until(EC.presence_of_element_located(locator))

    def wait_url_contains(self, fragment, timeout=None):
        return self._wait(timeout).until(EC.url_contains(fragment))

    # ---------- actions ----------
    def open(self, url):
        self.driver.get(url)

    def click(self, locator):
        self.wait_clickable(locator).click()

    def type_text(self, locator, text, clear_first=True):
        el = self.wait_visible(locator)
        if clear_first:
            el.clear()
        el.send_keys(text)

    def press_enter(self, locator):
        self.wait_visible(locator).send_keys(Keys.ENTER)

    def get_text(self, locator):
        return self.wait_visible(locator).text

    def get_attribute(self, locator, name):
        return self.wait_present(locator).get_attribute(name)

    def is_displayed(self, locator, timeout=5):
        try:
            return self.wait_visible(locator, timeout=timeout).is_displayed()
        except (TimeoutException, NoSuchElementException):
            return False

    def is_present(self, locator, timeout=5):
        try:
            self.wait_present(locator, timeout=timeout)
            return True
        except (TimeoutException, NoSuchElementException):
            return False

    def current_url(self):
        return self.driver.current_url
