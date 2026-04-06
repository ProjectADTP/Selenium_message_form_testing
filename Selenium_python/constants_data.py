from selenium.webdriver.common.by import By


CONFIG = {
    'base_url': 'https://www.testmuai.com/selenium-playground/simple-form-demo/',
    'window_size': (1920, 1080)
}


LOCATORS = {
    'single_input_field': {
        'input_field': (By.ID, "user-message"),
        'result_field': (By.ID, "message"),
        'button': (By.XPATH,"//button[contains(@id, 'showInput') and text()='Get Checked Value']")
        },
    'two_input_field':  {
        'first_input_field': (By.ID, "sum1"),
        'second_input_field': (By.ID, "sum2"),
        'result_field': (By.ID, "addmessage"),
        'button': (By.XPATH,"//button[contains(@type, 'button') and text()='Get Sum']")
        },
}


TEST_CASES = {
    'single_input_field': {
        'input': 'message',
        'result': 'message'
    },
    'two_input_field': {
        'input_first': '1234',
        'second_first': '5678',
        'result': '6912'
    }
}
