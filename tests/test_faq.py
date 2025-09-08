import pytest
import allure

from pages.main_page import MainPage


@allure.feature("FAQ")
@pytest.mark.faq
@pytest.mark.parametrize("index", list(range(8)))
def test_faq_item_opens(browser, base_url, index):
    page = MainPage(browser, base_url)
    page.open_home()
    page.open_question(index)
    answer = page.get_answer_text(index)
    assert len(answer) > 0


