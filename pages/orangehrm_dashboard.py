# from selenium.webdriver.common.by import By

# from utils.waits import wait_for_element

# class OrangeHRMDashboard:

#     def __init__(self, driver):

#         self.driver = driver

#         # LOCATOR FOR PIM MENU
#         self.pim_menu = (By.XPATH, "//span[@class='oxd-text oxd-text--span oxd-main-menu-item--name' and normalize-space()='PIM']")

#     def open_pim(self):

#         element = wait_for_element(self.driver, self.pim_menu)

#         element.click()

from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class OrangeHRMDashboard(BasePage):

    def __init__(self, driver):

        super().__init__(driver)

        # PIM menu locator
        self.pim_menu = (
            By.XPATH,
            "//span[@class='oxd-text oxd-text--span oxd-main-menu-item--name' and normalize-space()='PIM']"
        )

    def open_pim(self):
        self.get_element(self.pim_menu)

        self.click(self.pim_menu)