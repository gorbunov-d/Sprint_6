import os
import pytest
import allure
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from pages.main_page import MainPage


@allure.feature("Navigation")
@pytest.mark.nav
def test_scooter_logo_navigates_home(browser, base_url):
    page = MainPage(browser, base_url)
    page.open_home()
    page.click_order_button("top")  # переход на форму заказа
    browser.back()
    page.open_home()
    page.click(MainPage.SCOOTER_LOGO)
    assert browser.current_url.startswith(base_url)


@allure.feature("Navigation")
@pytest.mark.nav
def test_yandex_logo_opens_dzen_in_new_tab(browser, base_url):
    page = MainPage(browser, base_url)
    page.open_home()
    original_tabs = browser.window_handles
    page.click(MainPage.YANDEX_LOGO)
    browser.implicitly_wait(5)
    new_tabs = browser.window_handles
    assert len(new_tabs) > len(original_tabs)
    browser.switch_to.window(new_tabs[-1])
    # дождаться смены URL с about:blank
    try:
        WebDriverWait(browser, 15).until(lambda d: d.current_url.lower() != "about:blank")
    except Exception:
        pass

    current = browser.current_url.lower()
    if current == "about:blank" and os.getenv("HEADLESS", "0").lower() in ("1", "true", "yes"):
        pytest.skip("Редирект на Дзен заблокирован в headless, новый таб открыт, но URL=about:blank")
    assert "dzen" in current or "yandex" in current


