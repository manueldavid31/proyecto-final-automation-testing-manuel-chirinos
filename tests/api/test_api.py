
"""Pruebas automatizadas de API utilizando Requests."""

import logging
import requests

BASE_URL = "https://jsonplaceholder.typicode.com"


def test_obtener_publicacion():
    """Verifica que GET devuelva una publicación existente."""
    respuesta = requests.get(
        f"{BASE_URL}/posts/1",
        timeout=15
    )

    assert respuesta.status_code == 200

    datos = respuesta.json()

    assert datos["userId"] == 1
    assert datos["id"] == 1
    assert isinstance(datos["title"], str)
    assert isinstance(datos["body"], str)

    logging.info("GET: publicación obtenida correctamente.")


def test_crear_publicacion():
    """Verifica que POST permita enviar una nueva publicación."""
    nueva_publicacion = {
        "title": "Prueba automatizada",
        "body": "Publicación creada con Pytest y Requests",
        "userId": 1
    }

    respuesta = requests.post(
        f"{BASE_URL}/posts",
        json=nueva_publicacion,
        timeout=15
    )

    assert respuesta.status_code == 201

    datos = respuesta.json()

    assert datos["title"] == nueva_publicacion["title"]
    assert datos["body"] == nueva_publicacion["body"]
    assert datos["userId"] == nueva_publicacion["userId"]
    assert "id" in datos

    logging.info("POST: publicación creada correctamente.")


def test_eliminar_publicacion():
    """Verifica que DELETE responda correctamente."""
    respuesta = requests.delete(
        f"{BASE_URL}/posts/1",
        timeout=15
    )

    assert respuesta.status_code == 200

    logging.info("DELETE: solicitud de eliminación aceptada.")
def test_publicacion_inexistente():
    """Verifica que GET devuelva 404 para una publicación inexistente."""
    respuesta = requests.get(
        f"{BASE_URL}/posts/999999",
        timeout=15
    )

    assert respuesta.status_code == 404

    logging.info("GET: recurso inexistente devuelve 404 correctamente.")