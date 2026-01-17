from __future__ import annotations

from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from pages.base_page import BasePage


class HomePage(BasePage):
    URL = "https://insiderone.com/"

    HEADER = (By.CSS_SELECTOR, "header")
    MAIN = (By.TAG_NAME, "main")

    # Cookie banner container (CookieYes / GDPR Cookie Consent style)
    COOKIE_BAR = (By.ID, "cookie-law-info-bar")
    COOKIE_CONTAINER = (By.CSS_SELECTOR, ".wt-cli-cookie-bar-container")

    # Common accept buttons for this widget
    COOKIE_ACCEPT_ALL = (By.ID, "wt-cli-accept-all-btn")
    COOKIE_ACCEPT = (By.ID, "wt-cli-accept-btn")
    COOKIE_ACCEPT_FALLBACK = (
        By.XPATH,
        "//button[contains(@class,'cli_action_button') or contains(@class,'wt-cli-accept-btn') or contains(@class,'wt-cli-accept-all-btn')]"
        "[normalize-space()='Accept' or normalize-space()='Accept All' or contains(., 'Accept')]",
    )

    def open_home(self):
        self.open(self.URL)
        return self

    def accept_cookies(self):
        """
        Close the cookie banner on insiderone.com once at the beginning.
        Widget: wt-cli-cookie-bar-container / cookie-law-info-bar.
        """
        wait = WebDriverWait(self.driver, 6)

        # If banner is not present, do nothing
        try:
            wait.until(EC.presence_of_element_located(self.COOKIE_CONTAINER))
        except Exception:
            return self

        # Try "Accept All" first
        for locator in (self.COOKIE_ACCEPT_ALL, self.COOKIE_ACCEPT, self.COOKIE_ACCEPT_FALLBACK):
            try:
                btn = wait.until(EC.element_to_be_clickable(locator))
                btn.click()
                break
            except Exception:
                continue

        # Wait until banner disappears
        try:
            wait.until(EC.invisibility_of_element_located(self.COOKIE_BAR))
        except Exception:
            pass

        return self

    def assert_loaded(self):
        self.wait_visible(self.HEADER)
        self.wait_visible(self.MAIN)
        return self
