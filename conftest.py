from __future__ import annotations

import pytest
import os
from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions


def pytest_addoption(parser):
    parser.addoption(
        "--browser",
        action="store",
        default="chrome",
        choices=["chrome", "firefox"],
        help="Browser to run UI tests with: chrome or firefox",
    )
    parser.addoption(
        "--headless",
        action="store_true",
        default=False,
        help="Run browser in headless mode",
    )


@pytest.fixture
def driver(request):
    """
    WebDriver fixture.

    - Supports: Chrome, Firefox
    - Uses Selenium Manager (Selenium 4.6+) to resolve drivers automatically.
    - Headless mode supported via --headless.
    """
    browser = request.config.getoption("--browser").lower()
    headless = request.config.getoption("--headless")

    if browser == "chrome":
        options = ChromeOptions()

        # Keep the browser stable in CI/local
        options.add_argument("--window-size=1920,1080")

        if headless:
            # Chrome's modern headless mode
            options.add_argument("--headless=new")

        drv = webdriver.Chrome(options=options)

    elif browser == "firefox":
        options = FirefoxOptions()

        if headless:
            options.add_argument("-headless")

        drv = webdriver.Firefox(options=options)
        drv.set_window_size(1920, 1080)

    else:
        raise ValueError(f"Unsupported browser: {browser}")

    # Recommended baseline timeouts
    drv.implicitly_wait(0)
    drv.set_page_load_timeout(30)

    yield drv

    drv.quit()

@pytest.fixture(scope="session")
def petstore_base_url():
    return os.getenv("PETSTORE_BASE_URL", "https://petstore.swagger.io/v2")
