from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class SauceDemoLogin(BasePage):

    def __init__(self, driver):

        super().__init__(driver)

        self.username_input = (By.ID, "user-name")
        self.password_input = (By.ID, "password")
        self.login_button = (By.ID, "login-button")

    def login(self, username, password):

        self.type(self.username_input, username)
        self.type(self.password_input, password)
        self.click(self.login_button)