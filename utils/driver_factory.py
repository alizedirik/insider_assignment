from __future__ import annotations

from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions
from webdriver_manager.chrome import ChromeDriverManager
from webdriver_manager.firefox import GeckoDriverManager
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.firefox.service import Service as FirefoxService


def create_driver(browser: str = "chrome", headless: bool = False) -> webdriver.Remote:
    browser = (browser or "chrome").strip().lower()

    if browser == "chrome":
        options = ChromeOptions()
        options.add_argument("--window-size=1400,1000")
        if headless:
            options.add_argument("--headless=new")
        service = ChromeService(ChromeDriverManager().install())
        driver = webdriver.Chrome(service=service, options=options)

    elif browser == "firefox":
        options = FirefoxOptions()
        if headless:
            options.add_argument("-headless")
        service = FirefoxService(GeckoDriverManager().install())
        driver = webdriver.Firefox(service=service, options=options)
        driver.set_window_size(1400, 1000)

    else:
        raise ValueError(f"Unsupported browser: {browser}. Use chrome or firefox.")

    driver.implicitly_wait(0)
    return driver

