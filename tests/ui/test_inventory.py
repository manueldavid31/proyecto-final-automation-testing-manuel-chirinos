
"""Pruebas automatizadas del catálogo de SauceDemo."""

import logging

from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage


def preparar_catalogo(driver):
    """Inicia sesión y devuelve la página del catálogo."""
    login = LoginPage(driver)
    login.abrir()
    login.iniciar_sesion("standard_user", "secret_sauce")
    return InventoryPage(driver)


def test_catalogo_visible(driver):
    inventario = preparar_catalogo(driver)

    assert inventario.obtener_titulo() == "Products"

    productos = inventario.obtener_productos()
    assert len(productos) >= 1

    nombre, precio = inventario.obtener_primer_producto()
    assert nombre
    assert precio.startswith("$")

    logging.info("Catálogo visible. Primer producto: %s - %s", nombre, precio)


def test_ordenar_productos_alfabeticamente(driver):
    inventario = preparar_catalogo(driver)

    inventario.ordenar_por_nombre_ascendente()
    nombres = inventario.obtener_nombres()

    assert nombres == sorted(nombres)

    logging.info("Productos ordenados alfabéticamente de A a Z.")
