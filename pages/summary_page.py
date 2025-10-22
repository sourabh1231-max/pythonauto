from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class summary_page(BasePage):
 product=(By.XPATH, "//h4[@class='media-heading']")
 quantity=(By.ID, "exampleInputEmail1")
 checkout_button=(By.XPATH, "//button[normalize-space(.)='Checkout']")

 def __init__(self, driver, timeout: int = 10):
     # IMPORTANT: call BasePage constructor so self.wait is created
     super().__init__(driver, timeout=timeout)

 @staticmethod
 def _purchase_price_locator(price: int):
     # Robust to extra spaces: match "₹. 85000"
     return (
         By.XPATH,
         f"//td[@class='text-right']//strong[contains(normalize-space(.), '₹. {price}')]"
     )
     # If your UI sometimes shows commas (₹ 85,000), use this instead:
     # return (
     #     By.XPATH,
     #     f\"//td[@class='text-right']//strong["
     #     f"contains(translate(normalize-space(.),'₹.,  ',''), '{price}')]"
     # )

 def product_selection(self):
    return self.get_text(self.product)

 def quantity_selection(self):
    return self.get_value(self.quantity)

 def per_unit_cost(self,price: int):
     locator = self._purchase_price_locator(price)  # <-- CALL the builder
     return self.get_text(locator)


 def checkout(self):
     return self.click(self.checkout_button)




