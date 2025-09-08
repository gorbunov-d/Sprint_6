from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

from .base_page import BasePage


class OrderPage(BasePage):
    # Step 1
    FIRST_NAME = (By.XPATH, "//input[@placeholder='* Имя']")
    LAST_NAME = (By.XPATH, "//input[@placeholder='* Фамилия']")
    ADDRESS = (By.XPATH, "//input[@placeholder='* Адрес: куда привезти заказ']")
    METRO_STATION_INPUT = (By.XPATH, "//input[@placeholder='* Станция метро']")
    METRO_DROPDOWN_OPTIONS = (By.CSS_SELECTOR, "div.Order_Text__2broi")
    PHONE = (By.XPATH, "//input[@placeholder='* Телефон: на него позвонит курьер']")
    NEXT_BUTTON = (By.XPATH, "//button[contains(@class,'Button_Middle__1CSJM') and text()='Далее']")

    # Step 2
    DELIVERY_DATE = (By.XPATH, "//input[@placeholder='* Когда привезти самокат']")
    RENTAL_PERIOD = (By.CLASS_NAME, "Dropdown-root")
    RENTAL_OPTION = (By.CLASS_NAME, "Dropdown-option")
    RENTAL_MENU = (By.CLASS_NAME, "Dropdown-menu")
    COLOR_BLACK = (By.ID, "black")
    COLOR_GREY = (By.ID, "grey")
    COMMENT = (By.XPATH, "//input[@placeholder='Комментарий для курьера']")
    ORDER_BUTTON = (By.XPATH, "//button[contains(@class,'Button_Middle__1CSJM') and text()='Заказать']")
    CONFIRM_YES = (By.XPATH, "//button[text()='Да']")
    MODAL_HEADER = (By.CLASS_NAME, "Order_ModalHeader__3FDaJ")

    def fill_step_one(self, first_name: str, last_name: str, address: str, metro_query: str, phone: str) -> None:
        self.find(self.FIRST_NAME).send_keys(first_name)
        self.find(self.LAST_NAME).send_keys(last_name)
        self.find(self.ADDRESS).send_keys(address)
        self.find(self.METRO_STATION_INPUT).click()
        self.find(self.METRO_STATION_INPUT).send_keys(metro_query)
        options = self.find_all(self.METRO_DROPDOWN_OPTIONS)
        if options:
            options[0].click()
        self.find(self.PHONE).send_keys(phone)
        self.click(self.NEXT_BUTTON)

    def fill_step_two(self, date_str: str, rental_text: str, color: str, comment: str) -> None:
        date_input = self.find(self.DELIVERY_DATE)
        date_input.send_keys(date_str)
        # Закрыть календарь, чтобы он не перекрывал выпадающее меню
        try:
            date_input.send_keys(Keys.ESCAPE)
        except Exception:
            self.driver.execute_script("arguments[0].blur();", date_input)
        rental = self.find(self.RENTAL_PERIOD)
        try:
            rental.click()
        except Exception:
            self.js_click(rental)
        self.wait_visible(self.RENTAL_MENU)
        for option in self.find_all(self.RENTAL_OPTION):
            if rental_text in option.text:
                option.click()
                break
        if color == "black":
            self.find(self.COLOR_BLACK).click()
        elif color == "grey":
            self.find(self.COLOR_GREY).click()
        if comment:
            self.find(self.COMMENT).send_keys(comment)

    def submit_order(self) -> None:
        self.click(self.ORDER_BUTTON)
        self.click(self.CONFIRM_YES)

    def success_modal_text(self) -> str:
        return self.wait_visible(self.MODAL_HEADER).text


