from __future__ import annotations

import pytest

from pages.home_page import HomePage
from pages.careers_page import CareersQAPage
from pages.qa_jobs_page import QAJobsListingPage
from pages.job_detail_page import JobDetailPage


@pytest.mark.ui
def test_insider_qa_jobs_flow(driver):
    # 1) Home page + accept cookies once
    HomePage(driver).open_home().accept_cookies().assert_loaded()

    # 2) Careers QA -> See all QA jobs
    CareersQAPage(driver).open_careers_qa().click_see_all_qa_jobs()

    # Apply filters and validate
    listing = QAJobsListingPage(driver)
    listing.apply_location_istanbul()
    listing.apply_department_qa()
    listing.assert_jobs_match_filters()

    # 4) View role -> Lever
    listing.click_first_view_role()
    JobDetailPage(driver).assert_redirected_to_lever()
