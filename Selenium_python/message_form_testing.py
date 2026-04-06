#Импорт модуля time для работы с задержками
import time
# Импорт необходимых модулей Selenium для работы с Chrome
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
# Импорт webdriver-manager для автоматической установки драйвера Chrome последней версии
from webdriver_manager.chrome import ChromeDriverManager
# Импорт данных для заполнения форм
from constants_data import LOCATORS, CONFIG, TEST_CASES


def get_options(): # Опции драйвера с отключенными разрешениями и уведомлениями
    options = webdriver.ChromeOptions()
    # Не открывать браузер (режим headless)
    #options.add_argument("--headless")
    options.add_experimental_option("excludeSwitches", ['enable-automation'])
    options.add_argument("--disable-notifications")
    options.add_argument("--disable-infobars")
    prefs = {
        "credentials_enable_service": False,
        "profile.password_manager_enabled": False,
        "profile.password_manager_leak_detection": False,
        "profile.default_content_setting_values.notifications": 2,
        "profile.default_content_setting_values.geolocation": 2,
        "profile.default_content_setting_values.media_stream": 2,
        "translate": {"enabled": False},
    }
    options.add_experimental_option("prefs", prefs)
    return options


def test_singe_input_field(driver, locator, test_case):
    # Ввод данных в поле ввода
    driver.find_element(*locator.get('input_field')).send_keys(test_case.get('input'))
    time.sleep(0.1)
    # Нажатие кнопки отправки сообщения
    driver.find_element(*locator.get('button')).click()
    time.sleep(1)
    # Проверка отображения ведённого сообщения
    check_message_sending(driver, locator, test_case.get('result'))


def test_two_input_field(driver, locator, test_case):
    # Ввод данных в поля ввода
    driver.find_element(*locator.get('first_input_field')).send_keys(test_case.get('input_first'))
    driver.find_element(*locator.get('second_input_field')).send_keys(test_case.get('second_first'))
    time.sleep(0.1)
    # Нажатие кнопки отправки сообщения
    driver.find_element(*locator.get('button')).click()
    time.sleep(1)
    # Проверка результата суммы введённых значений
    check_message_sending(driver, locator, test_case.get('result'))


def check_message_sending(driver, locator, result):
    # Сравнение выведенного значения с ожидаемым
    current_result = driver.find_element(*locator.get('result_field')).text
    assert current_result == result, \
        f"Сообщения должны совпадать!Ожидалось: {result}, получено :{current_result}"


def main(): # Основная программа
    driver = None
    try:
        # Получение web драйвера браузера Chrome
        driver = webdriver.Chrome(
            options=get_options(),
            service=ChromeService(ChromeDriverManager().install())
        )
        # Переход на указанную страницу в браузере
        driver.get(CONFIG.get('base_url'))
        # Установка размера окна браузера в разрешение 1920x1080 (FHD)
        driver.set_window_size(*CONFIG.get('window_size'))
        print("Сайт открыт\n")
        time.sleep(3)

        # Нажатие на выпадающее меню и выбор страны
        test_singe_input_field(driver, LOCATORS.get('single_input_field'), TEST_CASES.get('single_input_field'))
        print('Сообщение в Single Input Field отправлено')

        test_two_input_field(driver, LOCATORS.get('two_input_field'), TEST_CASES.get('two_input_field'))
        print('Сообщение в Two Input Field отправлено')

    finally:
        if driver:
            time.sleep(1) #Задержка
            driver.quit() # Закрытие браузера
            print("\nСайт закрыт")
        else:
            print("Драйвер отсутсвует")


if __name__ == '__main__':
    main()