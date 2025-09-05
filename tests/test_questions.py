import pytest
from pages.main_page import MainPage

class TestQuestions:
    QUESTIONS_AND_ANSWERS = [
        ("Сколько это стоит? И как оплатить?", "Сутки — 400 рублей. Оплата курьеру — наличными или картой."),
        ("Хочу сразу несколько самокатов! Так можно?", "Пока что у нас так: один заказ — один самокат. Если хотите покататься с друзьями, можете просто сделать несколько заказов — один за другим."),
        # Добавьте остальные вопросы и ответы
    ]

    @pytest.mark.parametrize("question, expected_answer", QUESTIONS_AND_ANSWERS)
    def test_question_answer(self, driver, question, expected_answer):
        main_page = MainPage(driver)
        main_page.go_to_site()
        answer_text = main_page.click_question(question)
        assert answer_text == expected_answer