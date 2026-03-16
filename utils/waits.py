# from selenium.webdriver.support.ui import WebDriverWait
# from selenium.webdriver.support import expected_conditions as EC


# def wait_for_element(driver, locator, timeout=10):

#     wait = WebDriverWait(driver, timeout)

#     return wait.until(
#         EC.element_to_be_clickable(locator)
#     )


# def wait_for_elements(driver, locator, timeout=10):

#     wait = WebDriverWait(driver, timeout)

#     return wait.until(
#         EC.presence_of_all_elements_located(locator)
#     )


from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


DEFAULT_TIMEOUT = 10


def wait_for_element(driver, locator, timeout=DEFAULT_TIMEOUT):
    """
    Wait until element is visible on the page
    """
    wait = WebDriverWait(driver, timeout)

    return wait.until(
        EC.visibility_of_element_located(locator)
    )


def wait_for_clickable(driver, locator, timeout=DEFAULT_TIMEOUT):
    """
    Wait until element is clickable
    """
    wait = WebDriverWait(driver, timeout)

    return wait.until(
        EC.element_to_be_clickable(locator)
    )


def wait_for_elements(driver, locator, timeout=DEFAULT_TIMEOUT):
    """
    Wait until multiple elements are visible
    """
    wait = WebDriverWait(driver, timeout)

    return wait.until(
        EC.visibility_of_all_elements_located(locator)
    )


def wait_for_presence(driver, locator, timeout=DEFAULT_TIMEOUT):
    """
    Wait until element exists in DOM (not necessarily visible)
    """
    wait = WebDriverWait(driver, timeout)

    return wait.until(
        EC.presence_of_element_located(locator)
    )