from selenium.webdriver.common.by import By

class MainPageLocators:
    # Кнопка согласия на куки
    COOKIE_ACCEPT_BUTTON = [By.ID, 'rcc-confirm-button']
    
    # Сам блок аккордеона FAQ
    FAQ_BLOCK = [By.CLASS_NAME, 'accordion']

    # Динамический генератор локатора для вопроса (кнопки) по его индексу (0-7)
    @staticmethod
    def get_question_locator(index):
        return [By.ID, f'accordion__heading-{index}']

    # Динамический генератор локатора для ответа (панели с текстом) по индексу (0-7)
    @staticmethod
    def get_answer_locator(index):
        return [By.ID, f'accordion__panel-{index}']