from __future__ import annotations

from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class CareersQAPage(BasePage):
    URL = "https://insiderone.com/careers/quality-assurance/"

    SEE_ALL_QA_JOBS = (By.XPATH, "//a[contains(., 'See all QA jobs')]")

    def open_careers_qa(self):
        self.open(self.URL)
        return self

    def click_see_all_qa_jobs(self):
        self.click(self.SEE_ALL_QA_JOBS)
        return self
