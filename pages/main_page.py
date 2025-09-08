from selenium.webdriver.common.by import By

from .base_page import BasePage


class MainPage(BasePage):
    ORDER_BUTTONS = (By.CSS_SELECTOR, "button.Button_Button__ra12g")

    def question_heading(self, index: int):
        return (By.ID, f"accordion__heading-{index}")

    def question_panel(self, index: int):
        return (By.ID, f"accordion__panel-{index}")

    SCOOTER_LOGO = (By.CSS_SELECTOR, "a.Header_LogoScooter__3lsAR")
    YANDEX_LOGO = (By.CSS_SELECTOR, "a.Header_LogoYandex__3TSOI")

    def open_home(self) -> None:
        self.open("/")

    def click_order_button(self, position: str = "top") -> None:
        buttons = self.find_all(self.ORDER_BUTTONS)
        target = buttons[0] if position == "top" else buttons[-1]
        self.scroll_into_view(target)
        target.click()

    def open_question(self, index: int) -> None:
        heading = self.find(self.question_heading(index))
        self.scroll_into_view(heading)
        try:
            heading.click()
        except Exception:
            self.js_click(heading)

    def get_answer_text(self, index: int) -> str:
        panel = self.wait_visible(self.question_panel(index))
        return panel.text.strip()


