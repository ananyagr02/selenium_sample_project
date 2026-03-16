from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class SauceDemoProducts(BasePage):

    def __init__(self, driver):

        super().__init__(driver)

        # expensive product
        self.expensive_product_button = (
            By.ID,
            "add-to-cart-sauce-labs-fleece-jacket"
        )

        self.expensive_product_price = (
            By.XPATH,
            "//div[text()='Sauce Labs Fleece Jacket']/ancestor::div[@class='inventory_item']//div[@class='inventory_item_price']"
        )

        # cheap product
        self.cheap_product_button = (
            By.ID,
            "add-to-cart-sauce-labs-bike-light"
        )

        self.cheap_product_price = (
            By.XPATH,
            "//div[text()='Sauce Labs Bike Light']/ancestor::div[@class='inventory_item']//div[@class='inventory_item_price']"
        )

    def buy_based_on_balance(self, employees):

        updated_results = []

        for emp in employees:

            name = emp["name"]
            balance = float(emp["balance"].replace("$", ""))

            # Decide which product to buy
            if balance > 100:

                price_text = self.get_text(self.expensive_product_price)
                price = float(price_text.replace("$", ""))

                print(f"{name} buying expensive item (${price})")

                self.click(self.expensive_product_button)

            else:

                price_text = self.get_text(self.cheap_product_price)
                price = float(price_text.replace("$", ""))

                print(f"{name} buying cheap item (${price})")

                self.click(self.cheap_product_button)

            # Deduct product price
            new_balance = balance - price

            updated_results.append({
                "name": name,
                "initial_balance": f"${balance}",
                "purchase_price": f"${price}",
                "remaining_balance": f"${round(new_balance, 2)}"
            })

        return updated_results