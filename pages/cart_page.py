
"""Page Object para el carrito de compras de SauceDemo."""

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class CartPage:
    TITLE = (By.CLASS_NAME, "title")
    CART_ITEMS = (By.CLASS_NAME, "cart_item")
    PRODUCT_NAME = (By.CLASS_NAME, "inventory_item_name")
    CHECKOUT_BUTTON = (By.ID, "checkout")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def obtener_titulo(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.TITLE)
        ).text

    def obtener_productos(self):
        return self.wait.until(
            EC.presence_of_all_elements_located(self.CART_ITEMS)
        )

    def obtener_nombres_productos(self):
        productos = self.obtener_productos()
        return [
            producto.find_element(*self.PRODUCT_NAME).text
            for producto in productos
        ]

    def iniciar_checkout(self):
        self.wait.until(
            EC.element_to_be_clickable(self.CHECKOUT_BUTTON)
        ).click()