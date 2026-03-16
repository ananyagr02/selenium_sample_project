from selenium import webdriver
from selenium.webdriver.chrome.options import Options


def get_driver():

    chrome_options = Options()

    chrome_options.add_argument("--start-maximized")

    # Disable password manager completely
    chrome_prefs = {
        "credentials_enable_service": False,
        "profile.password_manager_enabled": False,
        "profile.password_manager_leak_detection": False
    }

    chrome_options.add_experimental_option("prefs", chrome_prefs)

    # Disable password breach warnings
    chrome_options.add_argument("--disable-save-password-bubble")
    chrome_options.add_argument("--disable-notifications")

    # Disable automation infobar
    chrome_options.add_argument("--disable-infobars")

    # Disable extensions
    chrome_options.add_argument("--disable-extensions")

    driver = webdriver.Chrome(options=chrome_options)

    return driver