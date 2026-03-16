# from selenium.webdriver.common.by import By
# from utils.waits import wait_for_element


# class UiBankLogin:

#     def __init__(self, driver):

#         self.driver = driver

#         self.username_input = (By.ID, "username")

#         self.password_input = (By.ID, "password")

#         self.login_button = (
#             By.XPATH,
#             "//form//button[normalize-space()='Sign In']"
#         )

#         # Privacy popup agree button
#         self.agree_button = (
#             By.XPATH,
#             "//button[contains(text(),'I agree to the Privacy Policy')]"
#         )

#     def login(self, username, password):

#         username_field = wait_for_element(self.driver, self.username_input)
#         username_field.send_keys(username)

#         password_field = wait_for_element(self.driver, self.password_input)
#         password_field.send_keys(password)

#         login_btn = wait_for_element(self.driver, self.login_button)
#         login_btn.click()

#         # Handle privacy popup
#         try:
#             agree_btn = wait_for_element(self.driver, self.agree_button, timeout=5)
#             agree_btn.click()
#         except:
#             pass


from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class UiBankLogin(BasePage):

    def __init__(self, driver):

        super().__init__(driver)

        self.username_input = (By.ID, "username")

        self.password_input = (By.ID, "password")

        self.login_button = (
            By.XPATH,
            "//form//button[normalize-space()='Sign In']"
        )

        # Privacy popup agree button
        self.agree_button = (
            By.XPATH,
            "//button[contains(text(),'I agree to the Privacy Policy')]"
        )

    def login(self, username, password):

        self.type(self.username_input, username)
        self.type(self.password_input, password)
        self.click(self.login_button)

        # Handle privacy popup if it appears
        try:
            self.click(self.agree_button)
        except:
            pass