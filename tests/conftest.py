
"""Configuración compartida por los tests."""

import logging
from datetime import datetime
from pathlib import Path

import pytest

from utils.browser import crear_driver


PROYECTO = Path(__file__).resolve().parents[1]
CARPETA_EVIDENCIAS = PROYECTO / "reports" / "evidencias"
CARPETA_EVIDENCIAS.mkdir(parents=True, exist_ok=True)

logging.basicConfig(
    filename=PROYECTO / "reports" / "ejecucion.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    encoding="utf-8",
)


@pytest.fixture
def driver():
    """Abre un navegador para cada test y lo cierra al terminar."""
    navegador = crear_driver()
    yield navegador
    navegador.quit()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Guarda una captura cuando falla un test de interfaz."""
    resultado = yield
    reporte = resultado.get_result()

    if reporte.when == "call" and reporte.failed:
        navegador = item.funcargs.get("driver")

        if navegador:
            fecha = datetime.now().strftime("%Y%m%d_%H%M%S")
            nombre = item.nodeid.replace("/", "_").replace("\\", "_")
            ruta = CARPETA_EVIDENCIAS / f"{fecha}_{nombre}.png"

            navegador.save_screenshot(str(ruta))
            logging.error(
                "Falló %s. Captura guardada en %s",
                item.nodeid,
                ruta
            )
