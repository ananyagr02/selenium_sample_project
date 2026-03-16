from driver_setup import get_driver

from config import (
    ORANGE_HRM_URL,
    ORANGE_USERNAME,
    ORANGE_PASSWORD,
    UIBANK_URL,
    UIBANK_USERNAME,
    UIBANK_PASSWORD,
    SAUCEDEMO_URL,
    SAUCEDEMO_USERNAME,
    SAUCEDEMO_PASSWORD
)

from pages.orangehrm_login import OrangeHRMLogin
from pages.orangehrm_dashboard import OrangeHRMDashboard
from pages.orangehrm_employee_list import OrangeHRMEmployeeList
from pages.orangehrm_employee_profile import OrangeHRMEmployeeProfile

from pages.uibank_login import UiBankLogin
from pages.uibank_accounts import UiBankAccounts

from pages.saucedemo_login import SauceDemoLogin
from pages.saucedemo_products import SauceDemoProducts


def main():

    driver = get_driver()

    # =====================================
    # ORANGE HRM — EXTRACT EMPLOYEES
    # =====================================

    driver.get(ORANGE_HRM_URL)

    login_page = OrangeHRMLogin(driver)
    login_page.login(ORANGE_USERNAME, ORANGE_PASSWORD)

    dashboard = OrangeHRMDashboard(driver)
    dashboard.open_pim()

    employee_page = OrangeHRMEmployeeList(driver)

    employees = employee_page.find_employees(
        ["rohilla", "butler", "brown", "david"]
    )

    print("\nEmployees found:", employees)

    # =====================================
    # UIBANK — GET ACCOUNT BALANCES
    # =====================================

    driver.get(UIBANK_URL)

    uibank_login = UiBankLogin(driver)
    uibank_login.login(UIBANK_USERNAME, UIBANK_PASSWORD)

    accounts_page = UiBankAccounts(driver)

    account_balances = accounts_page.extract_balances(employees)

    print("\nAccount balances:", account_balances)

    # =====================================
    # SAUCE DEMO — PURCHASE PRODUCTS
    # =====================================

    driver.get(SAUCEDEMO_URL)

    sauce_login = SauceDemoLogin(driver)
    sauce_login.login(SAUCEDEMO_USERNAME, SAUCEDEMO_PASSWORD)

    products_page = SauceDemoProducts(driver)

    final_transactions = products_page.buy_based_on_balance(account_balances)

    print("\nFINAL TRANSACTIONS:")
    for t in final_transactions:
        print(t)

    # =====================================
    # ORANGE HRM — UPDATE EMPLOYMENT STATUS
    # =====================================

    driver.get(ORANGE_HRM_URL)


    dashboard = OrangeHRMDashboard(driver)
    dashboard.open_pim()

    profile_page = OrangeHRMEmployeeProfile(driver)

    for transaction in final_transactions:

        name = transaction["name"]
        balance = float(transaction["remaining_balance"].replace("$", ""))

        first_name, last_name = name.split()

        profile_page.update_employment_status(
            first_name,
            last_name,
            balance
        )

    # =====================================
    # END
    # =====================================

    driver.quit()


if __name__ == "__main__":
    main()