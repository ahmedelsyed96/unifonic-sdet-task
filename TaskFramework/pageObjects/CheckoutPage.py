from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class CheckoutPage:

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def add_to_cart(self):
        self.driver.find_element("css selector", ".button.green.buybutton").click()

    def proceed_checkout(self):
        element =WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable((By.ID, "go-cart")))
        element.click()
        order = WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable((By.XPATH, "//a[@class='button back']")))
        order.click()
       # self.driver.find_element("css selector", "a[class='button back']").click()

    def order_count(self):
        cart_count = WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located((By.CSS_SELECTOR, "#cart-top"))
        )
        return cart_count.text
