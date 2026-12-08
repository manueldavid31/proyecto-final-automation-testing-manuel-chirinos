
"""Pruebas parametrizadas para el inicio de sesión."""

import json
import logging
from pathlib import Path

import pytest

from pages.login_page import LoginPage


RUTA_DATOS = (
    Path(__file__).resolve().parents[2] / "data" / "usuarios.json"
)

with open(RUTA_DATOS, encoding="utf-8") as archivo:
    DATOS_USUARIOS = json.load(archivo)["usuarios"]


@pytest.mark.parametrize("datos", DATOS_USUARIOS)
def test_inicio_sesion_parametrizado(driver, datos):
    login = LoginPage(driver)
    login.abrir()
    login.iniciar_sesion(datos["usuario"], datos["contrasena"])

    if datos["resultado"] == "exito":
        assert "/inventory.html" in driver.current_url
        logging.info("Inicio de sesión exitoso: %s", datos["usuario"])
    else:
        mensaje = login.obtener_error()
        assert mensaje
        assert "Epic sadface" in mensaje
        logging.info("Inicio de sesión rechazado: %s", datos["usuario"])
