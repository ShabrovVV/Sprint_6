from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class BasePage:
    def __init__(self, driver):
        self.driver = driver

    def find_element_with_wait(self, locator, time=10):
        # Ожидание появления элемента в DOM
        return WebDriverWait(self.driver, time).until(EC.presence_of_element_located(locator))

    def wait_element_to_be_clickable(self, locator, time=10):
        # Ожидание, пока элемент станет кликабельным
        return WebDriverWait(self.driver, time).until(EC.element_to_be_clickable(locator))

    def wait_element_to_be_visible(self, locator, time=10):
        # Ожидание, пока элемент станет видимым на странице
        return WebDriverWait(self.driver, time).until(EC.visibility_of_element_located(locator))

    def scroll_to_element(self, locator):
        # Прокрутка страницы до нужного элемента
        element = self.find_element_with_wait(locator)
        self.driver.execute_script("arguments[0].scrollIntoView();", element)

    def click_element(self, locator):
        # Ожидаем кликабельности и кликаем
        self.wait_element_to_be_clickable(locator).click()

    def get_element_text(self, locator):
        # Ожидаем видимости элемента и забираем его текст
        return self.wait_element_to_be_visible(locator).text