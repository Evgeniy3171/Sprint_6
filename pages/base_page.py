from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, ElementClickInterceptedException
import time
import allure

class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.base_url = "https://qa-scooter.praktikum-services.ru/"

    def find_element(self, locator, time=10):
        try:
            return WebDriverWait(self.driver, time).until(
                EC.visibility_of_element_located(locator),
                message=f"Can't find element by locator {locator}"
            )
        except TimeoutException:
            # Делаем скриншот при ошибке
            allure.attach(
                self.driver.get_screenshot_as_png(),
                name="screenshot",
                attachment_type=allure.attachment_type.PNG
            )
            raise

    def click_element(self, locator, time=10):
        try:
            element = self.find_element(locator, time)
            element.click()
        except (ElementClickInterceptedException, TimeoutException):
            # Если клик не удался, попробуем выполнить через JavaScript
            element = self.find_element(locator, time)
            self.driver.execute_script("arguments[0].scrollIntoView();", element)
            self.driver.execute_script("arguments[0].click();", element)

    def go_to_site(self):
        self.driver.get(self.base_url)
        self.close_cookie_banner()

    def close_cookie_banner(self):
        try:
            cookie_banner = WebDriverWait(self.driver, 3).until(
                EC.element_to_be_clickable((By.ID, "rcc-confirm-button"))
            )
            cookie_banner.click()
            time.sleep(0.5)
        except Exception:
            pass