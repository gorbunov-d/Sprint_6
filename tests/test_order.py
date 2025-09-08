import pytest
import allure

from pages.main_page import MainPage
from pages.order_page import OrderPage


data_sets = [
    {
        "first_name": "Иван",
        "last_name": "Иванов",
        "address": "Москва, Тверская 1",
        "metro": "Тверская",
        "phone": "+79998887766",
        "date": "01.12.2025",
        "rental": "сутки",
        "color": "black",
        "comment": "Позвонить за 10 минут",
    },
    {
        "first_name": "Петр",
        "last_name": "Петров",
        "address": "Москва, Арбат 10",
        "metro": "Арбатская",
        "phone": "+79995554433",
        "date": "05.12.2025",
        "rental": "двое суток",
        "color": "grey",
        "comment": "Код домофона 1234",
    },
]


@allure.feature("Order")
@pytest.mark.order
@pytest.mark.parametrize("entry_point", ["top", "bottom"])
@pytest.mark.parametrize("data", data_sets)
def test_positive_order_flow(browser, base_url, entry_point, data):
    main = MainPage(browser, base_url)
    main.open_home()
    main.click_order_button(position=entry_point)

    order = OrderPage(browser, base_url)
    order.fill_step_one(
        data["first_name"],
        data["last_name"],
        data["address"],
        data["metro"],
        data["phone"],
    )
    order.fill_step_two(
        data["date"],
        data["rental"],
        data["color"],
        data["comment"],
    )
    order.submit_order()
    assert "Заказ оформлен" in order.success_modal_text()


