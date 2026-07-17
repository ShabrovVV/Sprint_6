import pytest
import allure
from pages.main_page import MainPage
from pages.order_page import OrderPage

class TestOrder:

    @allure.title("Проверка флоу позитивного сценария заказа самоката")
    @allure.description("Проверяем весь путь оформления заказа через разные точки входа с разными наборами данных")
    @pytest.mark.parametrize(
        "entry_point, name, surname, address, metro_station, phone, date, rent_time, color, comment",
        [
            # Набор №1: Верхняя кнопка, Черный самокат
            ("top", "Иван", "Петров", "ул. Ленина, д. 10", "Черкизовская", "79991112233", "25.10.2026", "сутки", "black", "Позвонить за час"),
            # Набор №2: Нижняя кнопка, Серый самокат
            ("bottom", "Анна", "Смирнова", "проспект Мира, д. 15, кв. 4", "Сокольники", "89112223344", "01.11.2026", "двое суток", "grey", "")
        ]
    )
    def test_scooter_order_flow(self, driver, entry_point, name, surname, address, metro_station, phone, date, rent_time, color, comment):
        main_page = MainPage(driver)
        order_page = OrderPage(driver)
        
        # Шаг 1: Открываем сайт и принимаем куки
        driver.get("https://qa-scooter.praktikum-services.ru/") # url Самоката
        main_page.accept_cookies()
        
        # Шаг 2: Выбираем точку входа на основании параметров теста
        if entry_point == "top":
            main_page.click_header_order_button()
        elif entry_point == "bottom":
            main_page.click_bottom_order_button()
            
        # Шаг 3: Заполняем личные данные (Экран 1)
        order_page.fill_personal_data(name, surname, address, metro_station, phone)
        
        # Шаг 4: Заполняем данные аренды (Экран 2)
        order_page.fill_rent_data(date, rent_time, color, comment)
        
        # Шаг 5: Подтверждаем заказ в поп-апе
        order_page.confirm_order()
        
        # Шаг 6: Проверяем, что появилось окно успешного заказа
        assert order_page.is_order_success_modal_displayed(), "Модальное окно 'Заказ оформлен' не появилось"