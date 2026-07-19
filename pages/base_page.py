import allure
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class BasePage:
    def __init__(self, driver):
        self.driver = driver

    @allure.step("Открываем страницу: {url}")
    def open_page(self, url):
        self.driver.get(url)

    @allure.step("Ожидаем появления элемента в DOM")
    def find_element_with_wait(self, locator, time=10):
        return WebDriverWait(self.driver, time).until(EC.presence_of_element_located(locator))

    @allure.step("Ожидаем, пока элемент станет кликабельным")
    def wait_element_to_be_clickable(self, locator, time=10):
        return WebDriverWait(self.driver, time).until(EC.element_to_be_clickable(locator))

    @allure.step("Ожидаем видимости элемента на странице")
    def wait_element_to_be_visible(self, locator, time=10):
        return WebDriverWait(self.driver, time).until(EC.visibility_of_element_located(locator))

    @allure.step("Прокручиваем страницу до элемента")
    def scroll_to_element(self, locator):
        element = self.find_element_with_wait(locator)
        self.driver.execute_script("arguments[0].scrollIntoView();", element)

    @allure.step("Кликаем по элементу")
    def click_element(self, locator):
        self.wait_element_to_be_clickable(locator).click()

    @allure.step("Получаем текст элемента")
    def get_element_text(self, locator):
        return self.wait_element_to_be_visible(locator).text

    @allure.step("Получаем текущий URL страницы")
    def get_current_url(self):
        return self.driver.current_url

    @allure.step("Переключаемся на новую вкладку браузера")
    def switch_to_new_tab(self):
        # Ждем, пока вкладок станет больше одной
        WebDriverWait(self.driver, 10).until(lambda d: len(d.window_handles) > 1)
        # Переключаемся на вторую вкладку (индекс 1)
        new_window = self.driver.window_handles[1]
        self.driver.switch_to.window(new_window)

    @allure.step("Ожидаем, пока URL будет содержать текст: {text}")
    def wait_for_url_contains(self, text, time=10):
        WebDriverWait(self.driver, time).until(EC.url_contains(text))