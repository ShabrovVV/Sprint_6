from selenium.webdriver.common.by import By

class OrderPageLocators:
    # --- ЭКРАН 1: Для кого самокат ---
    INPUT_NAME = [By.XPATH, ".//input[@placeholder='* Имя']"]
    INPUT_SURNAME = [By.XPATH, ".//input[@placeholder='* Фамилия']"]
    INPUT_ADDRESS = [By.XPATH, ".//input[@placeholder='* Адрес: куда привезти заказ']"]
    INPUT_METRO = [By.XPATH, ".//input[@placeholder='* Станция метро']"]
    # Динамический локатор для выбора конкретной станции из выпадающего списка
    @staticmethod
    def get_metro_station_locator(station_name):
        return [By.XPATH, f".//li[@class='select-search__row']//div[text()='{station_name}']"]
    
    INPUT_PHONE = [By.XPATH, ".//input[@placeholder='* Телефон: на него позвонит курьер']"]
    BUTTON_NEXT = [By.XPATH, ".//button[text()='Далее']"]

    # --- ЭКРАН 2: Про аренду ---
    INPUT_DATE = [By.XPATH, ".//input[@placeholder='* Когда привезти самокат']"]
    DROPDOWN_RENT_TIME = [By.XPATH, ".//div[@class='Dropdown-control']"]
    # Динамический локатор для выбора срока аренды (например, "сутки", "двое суток")
    @staticmethod
    def get_rent_time_option_locator(option_text):
        return [By.XPATH, f".//div[@class='Dropdown-menu']/div[text()='{option_text}']"]

    # Чекбоксы цветов
    CHECKBOX_BLACK = [By.ID, "black"]
    CHECKBOX_GREY = [By.ID, "grey"]
    
    INPUT_COMMENT = [By.XPATH, ".//input[@placeholder='Комментарий для курьера']"]
    BUTTON_ORDER_FINAL = [By.XPATH, ".//div[contains(@class, 'Order_Buttons')]//button[text()='Заказать']"]

    # --- МОДАЛЬНОЕ ОКНО ПОДТВЕРЖДЕНИЯ ---
    BUTTON_YES = [By.XPATH, ".//button[text()='Да']"]
    # Заголовок окна успешного заказа ("Заказ оформлен")
    ORDER_SUCCESS_HEADER = [By.XPATH, ".//div[contains(@class, 'Order_ModalHeader') and text()='Заказ оформлен']"]