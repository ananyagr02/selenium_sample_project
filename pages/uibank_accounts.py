# from selenium.webdriver.common.by import By
# from utils.waits import wait_for_clickable, wait_for_elements, wait_for_element


# class UiBankAccounts:

#     def __init__(self, driver):

#         self.driver = driver

#         # account names on accounts page
#         self.account_names_locator = (
#             By.CSS_SELECTOR,
#             ".account-detail-container a"
#         )

#         # transaction rows on account page
#         self.transaction_rows_locator = (
#             By.CSS_SELECTOR,
#             "tbody tr"
#         )

#         # balance column inside transaction row
#         self.balance_cell_locator = (
#             By.CSS_SELECTOR,
#             "td.cdk-column-balance"
#         )

#         # back button from account page
#         self.back_button_locator = (
#             By.XPATH,
#             "//a[.//span[normalize-space()='arrow_back']]"
#         )

#     def extract_balances(self, employees):

#         results = []

#         # Read all account names once
#         account_elements = wait_for_elements(
#             self.driver,
#             self.account_names_locator
#         )

#         account_names = [
#             acc.text.strip().lower()
#             for acc in account_elements
#         ]

#         # Loop through employees extracted from OrangeHRM
#         for emp in employees:

#             full_name = f"{emp['first_name']} {emp['last_name']}".lower()

#             # Skip if employee has no UiBank account
#             if full_name not in account_names:
#                 print(f"No UiBank account for {full_name}")
#                 continue

#             # Re-locate accounts to avoid stale elements
#             account_elements = wait_for_elements(
#                 self.driver,
#                 self.account_names_locator
#             )

#             for account in account_elements:

#                 if account.text.strip().lower() == full_name:
#                     account.click()
#                     break

#             # Wait for transaction table
#             rows = wait_for_elements(
#                 self.driver,
#                 self.transaction_rows_locator
#             )

#             # If account has no transactions
#             if not rows:

#                 print(f"No transactions found for {full_name}")

#                 back_button = wait_for_clickable(
#                     self.driver,
#                     self.back_button_locator
#                 )
#                 back_button.click()

#                 wait_for_elements(
#                     self.driver,
#                     self.account_names_locator
#                 )

#                 continue

#             # Extract balance from first transaction
#             first_row = rows[0]

#             balance_cell = first_row.find_element(
#                 *self.balance_cell_locator
#             )

#             balance = balance_cell.text.strip()

#             results.append({
#                 "name": full_name,
#                 "balance": balance
#             })

#             # Go back to accounts page
#             back_button = wait_for_element(
#                 self.driver,
#                 self.back_button_locator
#             )

#             back_button.click()

#             wait_for_elements(
#                 self.driver,
#                 self.account_names_locator
#             )

#         return results


from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class UiBankAccounts(BasePage):

    def __init__(self, driver):

        super().__init__(driver)

        # account names on accounts page
        self.account_names_locator = (
            By.CSS_SELECTOR,
            ".account-detail-container a"
        )

        # transaction rows on account page
        self.transaction_rows_locator = (
            By.CSS_SELECTOR,
            "tbody tr"
        )

        # balance column inside transaction row
        self.balance_cell_locator = (
            By.CSS_SELECTOR,
            "td.cdk-column-balance"
        )

        # back button from account page
        self.back_button_locator = (
            By.XPATH,
            "//a[.//span[normalize-space()='arrow_back']]"
        )

    def extract_balances(self, employees):

        results = []

        # Read all account names once
        account_elements = self.get_elements(self.account_names_locator)

        account_names = [
            acc.text.strip().lower()
            for acc in account_elements
        ]

        # Loop through employees extracted from OrangeHRM
        for emp in employees:

            full_name = f"{emp['first_name']} {emp['last_name']}".lower()

            # Skip if employee has no UiBank account
            if full_name not in account_names:
                print(f"No UiBank account for {full_name}")
                continue

            # Re-locate accounts to avoid stale elements
            account_elements = self.get_elements(self.account_names_locator)

            for account in account_elements:

                if account.text.strip().lower() == full_name:
                    account.click()
                    break

            # Wait for transaction rows
            rows = self.get_elements(self.transaction_rows_locator)

            # If account has no transactions
            if not rows:

                print(f"No transactions found for {full_name}")

                self.click(self.back_button_locator)

                # wait until accounts page reloads
                self.get_elements(self.account_names_locator)

                continue

            # Extract balance from first transaction
            first_row = rows[0]

            balance_cell = first_row.find_element(
                *self.balance_cell_locator
            )

            balance = balance_cell.text.strip()

            results.append({
                "name": full_name,
                "balance": balance
            })

            # Go back to accounts page
            self.click(self.back_button_locator)

            # wait until accounts reload
            self.get_elements(self.account_names_locator)

        return results