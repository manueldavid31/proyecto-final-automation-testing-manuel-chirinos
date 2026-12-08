

"""Page Object para el catálogo de productos de SauceDemo."""

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium.webdriver.support import expected_conditions as EC


class InventoryPage:
    TITLE = (By.CLASS_NAME, "title")
    PRODUCTS = (By.CLASS_NAME, "inventory_item")
    PRODUCT_NAMES = (By.CLASS_NAME, "inventory_item_name")
    PRODUCT_PRICES = (By.CLASS_NAME, "inventory_item_price")
    SORT_SELECTOR = (By.CLASS_NAME, "product_sort_container")
    CART_LINK = (By.CLASS_NAME, "shopping_cart_link")
    CART_BADGE = (By.CLASS_NAME, "shopping_cart_badge")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def obtener_titulo(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.TITLE)
        ).text

    def obtener_productos(self):
        return self.wait.until(
            EC.presence_of_all_elements_located(self.PRODUCTS)
        )

    def obtener_nombres(self):
        elementos = self.driver.find_elements(*self.PRODUCT_NAMES)
        return [elemento.text for elemento in elementos]

    def obtener_primer_producto(self):
        producto = self.obtener_productos()[0]
        nombre = producto.find_element(*self.PRODUCT_NAMES).text
        precio = producto.find_element(*self.PRODUCT_PRICES).text
        return nombre, precio

    def agregar_primer_producto(self):
        producto = self.obtener_productos()[0]
        producto.find_element(By.TAG_NAME, "button").click()
        self.wait.until(
            EC.visibility_of_element_located(self.CART_BADGE)
        )

    def ordenar_por_nombre_ascendente(self):
        selector = self.wait.until(
            EC.visibility_of_element_located(self.SORT_SELECTOR)
        )
        Select(selector).select_by_value("az")

    def abrir_carrito(self):
        self.driver.find_element(*self.CART_LINK).click()

    def obtener_cantidad_carrito(self):
        return self.driver.find_element(*self.CART_BADGE).text
