from __future__ import annotations

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage


class QAJobsListingPage(BasePage):
    """
    Jobs listing page after clicking "See all QA jobs".

    Filters are native <select> elements:
    - Location: #filter-by-location
    - Department: #filter-by-department

    The UI updates the list asynchronously after changing selects.
    We wait until the job cards reflect the selected filters (best-effort).
    """

    FILTER_AREA = (By.ID, "career-position-filter")
    JOBS_LIST = (By.ID, "jobs-list")

    LOCATION_SELECT = (By.ID, "filter-by-location")
    DEPT_SELECT = (By.ID, "filter-by-department")

    JOB_CARDS = (
        By.XPATH,
        "//*[@id='jobs-list']//*[contains(@class,'card') or contains(@class,'job') or contains(@class,'position')]"
        "[.//button[contains(.,'View Role')] or .//a[contains(.,'View Role')] or .//*[contains(.,'View Role')]]",
    )
    VIEW_ROLE_BTN = (By.XPATH, ".//a[contains(., 'View Role')]|.//button[contains(., 'View Role')]")

    def wait_page_ready(self):
        wait = WebDriverWait(self.driver, 25)
        wait.until(EC.presence_of_element_located(self.FILTER_AREA))
        wait.until(EC.presence_of_element_located(self.JOBS_LIST))
        wait.until(EC.presence_of_element_located(self.LOCATION_SELECT))
        wait.until(EC.presence_of_element_located(self.DEPT_SELECT))
        # Ensure at least one card is present before we start filtering
        wait.until(EC.presence_of_element_located(self.JOB_CARDS))
        return self

    def _wait_select_has_options(self, select_locator, min_options: int = 2):
        def _has_enough_options(drv):
            el = drv.find_element(*select_locator)
            sel = Select(el)
            return len(sel.options) >= min_options

        WebDriverWait(self.driver, 25).until(_has_enough_options)

    def _select_first_matching(self, select_locator, candidates: list[str]) -> str:
        """
        Select the first visible-text option that matches one of the candidates.
        Returns the selected text.
        """
        el = WebDriverWait(self.driver, 15).until(EC.presence_of_element_located(select_locator))
        self.scroll_into_view(el)

        sel = Select(el)
        available = [opt.text.strip() for opt in sel.options]

        for text in candidates:
            if text in available:
                sel.select_by_visible_text(text)
                return text

        raise AssertionError(f"None of the options found. Candidates={candidates}, available={available}")

    def _count_cards_with_text(self, needle: str) -> int:
        """Count visible job cards whose text contains a substring."""
        cards = self.driver.find_elements(*self.JOB_CARDS)
        count = 0
        for c in cards:
            try:
                if c.is_displayed() and needle in (c.text or ""):
                    count += 1
            except Exception:
                continue
        return count

    def _wait_until_istanbul_visible(self):
        """
        Wait until at least one Istanbul job card appears.
        This indicates the list has reacted to the location filter.
        """
        WebDriverWait(self.driver, 25).until(lambda d: self._count_cards_with_text("Istanbul") > 0)

    def apply_location_istanbul(self):
        """
        Apply Location filter and wait for the listing to refresh.

        Priority:
        1) Istanbul, Turkiye
        2) Istanbul, Turkey
        3) Istanbul
        """
        self.wait_page_ready()
        self._wait_select_has_options(self.LOCATION_SELECT, min_options=2)

        selected = self._select_first_matching(
            self.LOCATION_SELECT,
            candidates=["Istanbul, Turkiye", "Istanbul, Turkey", "Istanbul"],
        )

        # Wait until the select reflects the chosen value
        WebDriverWait(self.driver, 10).until(
            lambda d: Select(d.find_element(*self.LOCATION_SELECT)).first_selected_option.text.strip() == selected
        )

        # Wait until UI updates: at least one Istanbul card should appear
        self._wait_until_istanbul_visible()

        return self

    def apply_department_qa(self):
        """
        Apply Department = Quality Assurance and wait for cards to contain 'Quality Assurance'.
        """
        self.wait_page_ready()
        self._wait_select_has_options(self.DEPT_SELECT, min_options=2)

        el = self.driver.find_element(*self.DEPT_SELECT)
        self.scroll_into_view(el)
        sel = Select(el)

        texts = [opt.text.strip() for opt in sel.options]
        assert "Quality Assurance" in texts, f"'Quality Assurance' not found in department options: {texts}"

        sel.select_by_visible_text("Quality Assurance")

        # Wait until the select reflects the chosen value
        WebDriverWait(self.driver, 10).until(
            lambda d: Select(d.find_element(*self.DEPT_SELECT)).first_selected_option.text.strip() == "Quality Assurance"
        )

        # Wait until UI updates: cards should contain 'Quality Assurance'
        WebDriverWait(self.driver, 25).until(lambda d: self._count_cards_with_text("Quality Assurance") > 0)

        return self

    def get_job_cards(self):
        self.wait_page_ready()
        return self.wait_all_visible(self.JOB_CARDS)

    def assert_jobs_match_filters(self):
        """
        Assert in a stable way:

        - All cards should be in the 'Quality Assurance' department.
        - At least one card should contain 'Istanbul' (proves location filter had an effect).
        """
        cards = self.get_job_cards()
        assert len(cards) > 0, "Jobs list is empty after applying filters."

        istanbul_found = False

        for idx, card in enumerate(cards, start=1):
            text = (card.text or "").strip()
            assert "Quality Assurance" in text, f"[{idx}] Missing 'Quality Assurance' in job card:\n{text}"
            if "Istanbul" in text:
                istanbul_found = True

        assert istanbul_found, "No job card contains 'Istanbul' after selecting Istanbul location."

        return self

    def click_first_view_role(self):
        cards = self.get_job_cards()
        btn = cards[0].find_element(*self.VIEW_ROLE_BTN)
        self.scroll_into_view(btn)
        try:
            btn.click()
        except Exception:
            self.driver.execute_script("arguments[0].click();", btn)
        return self
