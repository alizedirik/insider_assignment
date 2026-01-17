from __future__ import annotations

from selenium.webdriver.support.ui import WebDriverWait

from pages.base_page import BasePage


class JobDetailPage(BasePage):
    def assert_redirected_to_lever(self):
        """
        Validates that the job detail page is opened on Lever.

        Flow:
        1) Wait for a new tab to open (if it does)
        2) Switch to the newest tab
        3) Assert URL contains 'lever.co'
        """

        wait = WebDriverWait(self.driver, 15)

        original_handle = self.driver.current_window_handle

        # Step 1: wait for new tab
        try:
            wait.until(lambda d: len(d.window_handles) > 1)
        except Exception:
            pass  # same-tab navigation is also acceptable

        # Step 2: switch to the new tab if needed
        handles = self.driver.window_handles
        if len(handles) > 1:
            new_handles = [h for h in handles if h != original_handle]
            if new_handles:
                self.driver.switch_to.window(new_handles[-1])

        # Step 3: validate Lever URL
        wait.until(lambda d: "lever.co" in d.current_url)

        return self
