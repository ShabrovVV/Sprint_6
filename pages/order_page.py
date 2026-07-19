import allure
from selenium.webdriver.common.keys import Keys
from pages.base_page import BasePage
from locators.order_page_locators import OrderPageLocators

class OrderPage(BasePage):

    @allure.step("Заполняем первую часть формы заказа: {name} {surname}")
    def fill_personal_data(self, name, surname, address, metro_station, phone):
        self.find_element_with_wait(OrderPageLocators.INPUT_NAME).send_keys(name)
        self.find_element_with_wait(OrderPageLocators.INPUT_SURNAME).send_keys(surname)
        self.find_element_with_wait(OrderPageLocators.INPUT_ADDRESS).send_keys(address)
        
        # Выбор метро
        self.click_element(OrderPageLocators.INPUT_METRO)
        metro_locator = OrderPageLocators.get_metro_station_locator(metro_station)
        self.scroll_to_element(metro_locator)
        self.click_element(metro_locator)
        
        self.find_element_with_wait(OrderPageLocators.INPUT_PHONE).send_keys(phone)
        self.click_element(OrderPageLocators.BUTTON_NEXT)

    @allure.step("Заполняем вторую часть формы заказа: дата {date}, срок {rent_time}")
    def fill_rent_data(self, date, rent_time, color, comment=""):
        # Ввод даты и закрытие календаря через Enter
        date_input = self.find_element_with_wait(OrderPageLocators.INPUT_DATE)
        date_input.send_keys(date)
        date_input.send_keys(Keys.ENTER)
        
        # Выбор срока аренды
        self.click_element(OrderPageLocators.DROPDOWN_RENT_TIME)
        rent_option_locator = OrderPageLocators.get_rent_time_option_locator(rent_time)
        self.click_element(rent_option_locator)
        
        # Выбор цвета
        if color == "black":
            self.click_element(OrderPageLocators.CHECKBOX_BLACK)
        elif color == "grey":
            self.click_element(OrderPageLocators.CHECKBOX_GREY)
            
        if comment:
            self.find_element_with_wait(OrderPageLocators.INPUT_COMMENT).send_keys(comment)
            
        self.click_element(OrderPageLocators.BUTTON_ORDER_FINAL)

    @allure.step("Подтверждаем заказ в модальном окне")
    def confirm_order(self):
        self.click_element(OrderPageLocators.BUTTON_YES)

    @allure.step("Проверяем, что появилось окно об успешном создании заказа")
    def is_order_success_modal_displayed(self):
        # Метод вернет True, если элемент отобразился, иначе упадет по таймауту (что нам и нужно для теста)
        return self.wait_element_to_be_visible(OrderPageLocators.ORDER_SUCCESS_HEADER).is_displayed()