from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class OrangeHRMEmployeeProfile(BasePage):

    def __init__(self, driver):

        super().__init__(driver)

        self.employee_search_input = (
            By.XPATH,
            "//input[@placeholder='Type for hints...']"
        )

        self.search_button = (
            By.XPATH,
            "//button[normalize-space()='Search']"
        )

        self.employee_row = (
            By.CSS_SELECTOR,
            ".oxd-table-body .oxd-table-row"
        )

        self.job_tab = (
            By.XPATH,
            "//a[normalize-space()='Job']"
        )

        self.employment_dropdown = (
            By.XPATH,
            "//label[normalize-space()='Employment Status']/ancestor::div[contains(@class,'oxd-input-group')]//div[contains(@class,'oxd-select-text')]"
        )

        self.save_button = (
            By.XPATH,
            "//button[normalize-space()='Save']"
        )

        self.pim_menu = (
            By.XPATH,
            "//span[normalize-space()='PIM']"
        )

    def update_employment_status(self, first_name, last_name, balance):

        full_name = f"{first_name} {last_name}"

        # Search employee
        self.type(self.employee_search_input, full_name)
        self.click(self.search_button)

        rows = self.get_elements(self.employee_row)

        if not rows:
            print(f"{full_name} not found")
            return

        # Open employee profile
        rows[0].click()

        # Go to Job tab
        self.click(self.job_tab)

        # Open Employment Status dropdown
        self.click(self.employment_dropdown)

        # Decide status based on balance
        if balance > 100:
            status = "Full-Time Contract"
        else:
            status = "Freelance"

        status_option = (
            By.XPATH,
            f"//div[@role='option']//span[normalize-space()='{status}']"
        )

        # Select dropdown option
        self.click(status_option)

        # Save changes
        self.click(self.save_button)

        print(f"{full_name} updated → {status}")

        # Return to PIM employee list for next search
        self.click(self.pim_menu)