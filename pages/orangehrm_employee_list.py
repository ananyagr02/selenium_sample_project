# from selenium.webdriver.common.by import By
# from utils.waits import wait_for_elements


# class OrangeHRMEmployeeList:

#     # Column indices
#     CHECKBOX_COL = 0
#     EMPLOYEE_ID_COL = 1
#     FIRST_NAME_COL = 2
#     LAST_NAME_COL = 3

#     def __init__(self, driver):

#         self.driver = driver

#         self.rows_locator = (
#             By.CSS_SELECTOR,
#             ".oxd-table-body .oxd-table-row"
#         )

#         self.cells_locator = (
#             By.CLASS_NAME,
#             "oxd-table-cell"
#         )

#         self.next_button_locator = (
#             By.XPATH,
#             "//i[contains(@class,'bi-chevron-right')]/ancestor::button"
#         )

#     def find_employees(self, target_last_names):

#         employees_found = []

#         # normalize search terms
#         target_last_names = [name.lower() for name in target_last_names]

#         while True:

#             rows = wait_for_elements(self.driver, self.rows_locator)

#             for row in rows:

#                 cells = row.find_elements(*self.cells_locator)

#                 if len(cells) <= self.LAST_NAME_COL:
#                     continue

#                 employee_id = cells[self.EMPLOYEE_ID_COL].text.strip()
#                 first_name = cells[self.FIRST_NAME_COL].text.strip()
#                 last_name = cells[self.LAST_NAME_COL].text.strip().lower()

#                 if last_name in target_last_names:

#                     employee_data = {
#                         "id": employee_id,
#                         "first_name": first_name,
#                         "last_name": last_name
#                     }

#                     employees_found.append(employee_data)

#                     print("MATCH FOUND:", employee_data)

#             # Pagination handling
#             next_buttons = self.driver.find_elements(*self.next_button_locator)

#             if not next_buttons:
#                 print("No more pages.")
#                 break

#             next_button = next_buttons[0]
#             next_button.click()

#             # wait for new page rows
#             wait_for_elements(self.driver, self.rows_locator)

#         return employees_found

from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class OrangeHRMEmployeeList(BasePage):

    # Column indices
    CHECKBOX_COL = 0
    EMPLOYEE_ID_COL = 1
    FIRST_NAME_COL = 2
    LAST_NAME_COL = 3

    def __init__(self, driver):

        super().__init__(driver)

        self.rows_locator = (
            By.CSS_SELECTOR,
            ".oxd-table-body .oxd-table-row"
        )

        self.cells_locator = (
            By.CLASS_NAME,
            "oxd-table-cell"
        )

        self.next_button_locator = (
            By.XPATH,
            "//i[contains(@class,'bi-chevron-right')]/ancestor::button"
        )

    def find_employees(self, target_last_names):

        employees_found = []

        # normalize search terms
        target_last_names = [name.lower() for name in target_last_names]

        while True:

            rows = self.get_elements(self.rows_locator)

            for row in rows:

                cells = row.find_elements(*self.cells_locator)

                if len(cells) <= self.LAST_NAME_COL:
                    continue

                employee_id = cells[self.EMPLOYEE_ID_COL].text.strip()
                first_name = cells[self.FIRST_NAME_COL].text.strip()
                last_name = cells[self.LAST_NAME_COL].text.strip().lower()

                if last_name in target_last_names:

                    employee_data = {
                        "id": employee_id,
                        "first_name": first_name,
                        "last_name": last_name
                    }

                    employees_found.append(employee_data)

                    print("MATCH FOUND:", employee_data)

            # Pagination handling
            next_buttons = self.driver.find_elements(*self.next_button_locator)

            if not next_buttons:
                print("No more pages.")
                break

            next_button = next_buttons[0]
            next_button.click()

            # wait until next page loads
            self.get_elements(self.rows_locator)

        return employees_found