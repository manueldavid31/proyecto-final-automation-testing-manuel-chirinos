
"""Pruebas automatizadas del carrito y checkout."""

import logging

from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage


def preparar_carrito(driver):
    """Inicia sesión, agrega un producto y abre el carrito."""
    login = LoginPage(driver)
    login.abrir()
    login.iniciar_sesion("standard_user", "secret_sauce")

    inventario = InventoryPage(driver)
    nombre, _ = inventario.obtener_primer_producto()
    inventario.agregar_primer_producto()
    inventario.abrir_carrito()

    return CartPage(driver), nombre


def test_agregar_producto_al_carrito(driver):
    carrito, nombre = preparar_carrito(driver)

    assert carrito.obtener_titulo() == "Your Cart"
    assert nombre in carrito.obtener_nombres_productos()

    logging.info("Producto verificado en el carrito: %s", nombre)


def test_completar_checkout(driver):
    carrito, nombre = preparar_carrito(driver)

    assert nombre in carrito.obtener_nombres_productos()

    carrito.iniciar_checkout()

    checkout = CheckoutPage(driver)
    checkout.completar_datos(
        nombre="Manuel",
        apellido="Chirinos",
        codigo_postal="1000"
    )

    checkout.continuar()

    print("URL DESPUÉS DE CONTINUAR:", driver.current_url)
    print("PÁGINA DESPUÉS DE CONTINUAR:")
    print(driver.find_element("tag name", "body").text)

    checkout.finalizar_compra()

    mensaje = checkout.obtener_mensaje_confirmacion()

    assert mensaje == "Thank you for your order!"

    logging.info("Checkout completado correctamente.")
