from selenium.webdriver.common.by import By

from .base_page import BasePage


class Header(BasePage):
    SCOOTER_LOGO = (By.CSS_SELECTOR, "a.Header_LogoScooter__3lsAR")
    YANDEX_LOGO = (By.CSS_SELECTOR, "a.Header_LogoYandex__3TSOI")

    def click_scooter_logo(self) -> None:
        self.click(self.SCOOTER_LOGO)

    def click_yandex_logo(self) -> None:
        self.click(self.YANDEX_LOGO)


