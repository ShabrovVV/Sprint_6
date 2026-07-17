import allure
from pages.base_page import BasePage
from locators.main_page_locators import MainPageLocators

class MainPage(BasePage):
    
    @allure.step("Открываем главную страницу Самоката")
    def open_main_page(self):
        self.driver.get("https://qa-mesto.praktikum-services.ru/") # Ссылка на Самокат будет вести сюда
        
    @allure.step("Принимаем куки, если баннер отображается")
    def accept_cookies(self):
        self.click_element(MainPageLocators.COOKIE_ACCEPT_BUTTON)

    @allure.step("Скроллим до блока FAQ («Вопросы о важном»)")
    def scroll_to_faq(self):
        self.scroll_to_element(MainPageLocators.FAQ_BLOCK)

    @allure.step("Кликаем по вопросу №{index}")
    def click_faq_question(self, index):
        locator = MainPageLocators.get_question_locator(index)
        self.click_element(locator)

    @allure.step("Получаем текст ответа №{index}")
    def get_faq_answer_text(self, index):
        locator = MainPageLocators.get_answer_locator(index)
        return self.get_element_text(locator)
    
    @allure.step("Кликаем по верхней кнопке «Заказать» в шапке")
    def click_header_order_button(self):
        self.click_element(MainPageLocators.HEADER_ORDER_BUTTON)

    @allure.step("Кликаем по нижней кнопке «Заказать»")
    def click_bottom_order_button(self):
        self.scroll_to_element(MainPageLocators.BOTTOM_ORDER_BUTTON)
        self.click_element(MainPageLocators.BOTTOM_ORDER_BUTTON)

    @allure.step("Кликаем на логотип «Самоката»")
    def click_scooter_logo(self):
        self.click_element(MainPageLocators.SCOOTER_LOGO)

    @allure.step("Кликаем на логотип Яндекса")
    def click_yandex_logo(self):
        self.click_element(MainPageLocators.YANDEX_LOGO)