import os
import allure
import pytest
from selenium import webdriver
from selenium.webdriver.firefox.options import Options as FirefoxOptions
from selenium.webdriver.firefox.service import Service as FirefoxService


@pytest.fixture(scope="session")
def base_url() -> str:
    return "https://qa-scooter.praktikum-services.ru/"


@pytest.fixture(scope="function")
def browser():
    options = FirefoxOptions()
    headless_flag = os.getenv("HEADLESS", "0").lower() in ("1", "true", "yes")
    if headless_flag:
        options.add_argument("-headless")

    # Rely on Selenium Manager or system geckodriver in PATH
    service = FirefoxService()
    driver = webdriver.Firefox(service=service, options=options)
    driver.set_window_size(1280, 900)
    yield driver
    driver.quit()


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()
    setattr(item, "rep_" + rep.when, rep)


@pytest.fixture(autouse=True)
def _attach_screenshot_on_failure(request, browser):
    yield
    rep = getattr(request.node, "rep_call", None)
    if rep and rep.failed:
        try:
            png = browser.get_screenshot_as_png()
            allure.attach(
                png,
                name="screenshot",
                attachment_type=allure.attachment_type.PNG,
            )
        except Exception:
            pass


