
"""Page Object para la página de inicio de sesión de SauceDemo."""

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class LoginPage:
    URL = "https://www.saucedemo.com/"

    USERNAME = (By.ID, "user-name")
    PASSWORD = (By.ID, "password")
    LOGIN_BUTTON = (By.ID, "login-button")
    ERROR_MESSAGE = (By.CSS_SELECTOR, "[data-test='error']")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def abrir(self):
        self.driver.get(self.URL)

    def iniciar_sesion(self, usuario, contrasena):
        self.wait.until(
            EC.visibility_of_element_located(self.USERNAME)
        ).send_keys(usuario)

        self.driver.find_element(*self.PASSWORD).send_keys(contrasena)
        self.driver.find_element(*self.LOGIN_BUTTON).click()

    def obtener_error(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.ERROR_MESSAGE)
        ).text
