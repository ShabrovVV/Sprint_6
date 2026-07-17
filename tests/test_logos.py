import pytest
import allure
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages.main_page import MainPage

class TestLogos:

    @allure.title("Проверка клика на логотип «Самоката»")
    @allure.description("Проверяем, что при клике на логотип «Самоката» со страницы заказа происходит переход на главную страницу")
    def test_scooter_logo_navigates_to_home(self, driver):
        main_page = MainPage(driver)
        
        # Шаг 1: Открываем главную и переходим на страницу заказа, чтобы уйти с главной
        driver.get("https://qa-scooter.praktikum-services.ru/")
        main_page.accept_cookies()
        main_page.click_header_order_button()
        
        # Шаг 2: Кликаем на логотип Самоката
        main_page.click_scooter_logo()
        
        # Шаг 3: Проверяем, что URL снова стал главной страницей
        expected_url = "https://qa-scooter.praktikum-services.ru/"
        assert driver.current_url == expected_url, f"Ожидали URL {expected_url}, но получили {driver.current_url}"

    @allure.title("Проверка клика на логотип Яндекса и редиректа на Дзен")
    @allure.description("Проверяем, что клик на логотип Яндекса открывает Дзен в новой вкладке")
    def test_yandex_logo_redirects_to_dzen(self, driver):
        main_page = MainPage(driver)
        
        # Шаг 1: Открываем главную страницу
        driver.get("https://qa-scooter.praktikum-services.ru/")
        main_page.accept_cookies()
        
        # Шаг 2: Кликаем на логотип Яндекса
        main_page.click_yandex_logo()
        
        # Шаг 3: Ждем, пока в браузере откроется вторая вкладка (window handle)
        WebDriverWait(driver, 10).until(lambda d: len(d.window_handles) > 1)
        
        # Шаг 4: Переключаемся на новую вкладку (она будет под индексом 1)
        new_window = driver.window_handles[1]
        driver.switch_to.window(new_window)
        
        # Шаг 5: Ждем, пока в URL появится домен dzen.ru
        WebDriverWait(driver, 10).until(EC.url_contains("dzen.ru"))
        
        # Шаг 6: Проверяем, что мы действительно на Дзене
        assert "dzen.ru" in driver.current_url, f"Редирект на dzen.ru не произошел. Текущий URL: {driver.current_url}"