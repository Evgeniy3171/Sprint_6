from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from .base_page import BasePage
import allure

class MainPage(BasePage):
    # Обновленные локаторы
    SCOOTER_LOGO = (By.XPATH, "//a[@href='/']")
    YANDEX_LOGO = (By.XPATH, "//a[@href='//yandex.ru']")
    ORDER_BUTTON_TOP = (By.XPATH, "//button[text()='Заказать' and contains(@class, 'Button_Button__ra12g')]")
    ORDER_BUTTON_BOTTOM = (By.XPATH, "//div[contains(@class, 'Home_FinishButton')]//button[text()='Заказать']")
    
    # Локаторы для вопросов
    QUESTION_LOCATOR = "//div[contains(text(), '{}')]/.."
    ANSWER_LOCATOR = "//div[contains(text(), '{}')]/../following-sibling::div//p"

    @allure.step("Нажать на вопрос: {question_text}")
    def click_question(self, question_text):
        # Прокручиваем к элементу
        question_locator = (By.XPATH, self.QUESTION_LOCATOR.format(question_text))
        question = self.find_element(question_locator)
        self.driver.execute_script("arguments[0].scrollIntoView();", question)
        
        # Ждем кликабельности и кликаем
        WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(question_locator)
        )
        self.click_element(question_locator)
        
        # Ждем появления ответа и возвращаем текст
        answer_locator = (By.XPATH, self.ANSWER_LOCATOR.format(question_text))
        WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located(answer_locator)
        )
        return self.find_element(answer_locator).text

    @allure.step("Нажать на логотип Самоката")
    def click_scooter_logo(self):
        self.click_element(self.SCOOTER_LOGO)

    @allure.step("Нажать на логотип Яндекса")
    def click_yandex_logo(self):
        self.click_element(self.YANDEX_LOGO)