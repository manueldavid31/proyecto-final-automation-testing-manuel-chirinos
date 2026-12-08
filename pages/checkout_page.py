
"""Page Object para el proceso de compra de SauceDemo."""

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class CheckoutPage:
    FIRST_NAME = (By.ID, "first-name")
    LAST_NAME = (By.ID, "last-name")
    POSTAL_CODE = (By.ID, "postal-code")
    CONTINUE_BUTTON = (By.ID, "continue")
    FINISH_BUTTON = (By.ID, "finish")
    COMPLETE_MESSAGE = (By.CLASS_NAME, "complete-header")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 20)

    def completar_datos(self, nombre, apellido, codigo_postal):
        self.wait.until(
            EC.visibility_of_element_located(self.FIRST_NAME)
        ).send_keys(nombre)
        self.driver.find_element(*self.LAST_NAME).send_keys(apellido)
        self.driver.find_element(*self.POSTAL_CODE).send_keys(codigo_postal)

    def continuar(self):
        self.wait.until(
            EC.element_to_be_clickable(self.CONTINUE_BUTTON)
        ).click()

    def finalizar_compra(self):
        boton = self.wait.until(
            EC.element_to_be_clickable(self.FINISH_BUTTON)
        )
        boton.click()

    def obtener_mensaje_confirmacion(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.COMPLETE_MESSAGE)
        ).text