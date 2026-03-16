from utils.waits import (
    wait_for_element,
    wait_for_elements,
    wait_for_clickable
)


class BasePage:

    def __init__(self, driver):
        self.driver = driver

    def click(self, locator):

        element = wait_for_clickable(self.driver, locator)
        element.click()

    def type(self, locator, text):

        element = wait_for_element(self.driver, locator)
        element.clear()
        element.send_keys(text)

    def get_element(self, locator):

        return wait_for_element(self.driver, locator)

    def get_elements(self, locator):

        return wait_for_elements(self.driver, locator)

    def get_text(self, locator):

        element = wait_for_element(self.driver, locator)
        return element.text

    def open(self, url):

        self.driver.get(url)