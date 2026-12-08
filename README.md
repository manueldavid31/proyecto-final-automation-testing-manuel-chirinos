# Proyecto Final - Automation Testing

Proyecto de automatización de pruebas utilizando **Python, Selenium WebDriver, Pytest y Requests**. Se realizan pruebas sobre la aplicación web SauceDemo y pruebas de API mediante JSONPlaceholder.

## Objetivo

Desarrollar un framework de automatización que permita verificar funcionalidades de una aplicación web y servicios API, aplicando buenas prácticas de organización y mantenimiento del código.

## Funcionalidades automatizadas

### Pruebas UI - SauceDemo

1. Inicio de sesión exitoso y fallido.
2. Validación de usuarios mediante datos parametrizados desde JSON.
3. Visualización del catálogo de productos.
4. Ordenamiento alfabético de productos.
5. Incorporación de productos al carrito.
6. Verificación del contenido del carrito.
7. Proceso de checkout y confirmación de compra.

### Pruebas API - JSONPlaceholder

1. GET: obtener una publicación.
2. POST: enviar una nueva publicación.
3. DELETE: enviar una solicitud de eliminación.
4. GET: verificar respuesta 404 para una publicación inexistente.

**Nota:** JSONPlaceholder es una API de prueba. Las operaciones POST y DELETE simulan las modificaciones y no persisten los cambios como una API de producción.

## Tecnologías utilizadas

- Python 3.10 o superior.
- Selenium WebDriver.
- Pytest.
- Requests.
- pytest-html.
- Google Chrome.
- Git y GitHub.

## Arquitectura y organización

El proyecto utiliza el patrón **Page Object Model (POM)** para separar las interacciones con la interfaz de usuario de los casos de prueba.

## Estructura del proyecto

```text
pre-entrega-automation-testing/
├── data/
│   └── usuarios.json
├── pages/
│   ├── __init__.py
│   ├── login_page.py
│   ├── inventory_page.py
│   ├── cart_page.py
│   └── checkout_page.py
├── reports/
│   ├── evidencias/
│   ├── reporte.html
│   └── ejecucion.log
├── tests/
│   ├── api/
│   │   └── test_api.py
│   ├── ui/
│   │   ├── test_login.py
│   │   ├── test_inventory.py
│   │   └── test_cart_checkout.py
│   └── conftest.py
├── utils/
│   ├── __init__.py
│   └── browser.py
├── .gitignore
├── pytest.ini
├── requirements.txt
└── README.md
```

## Requisitos previos

- Python instalado.
- Google Chrome instalado.
- Conexión a Internet.

El proyecto utiliza ChromeDriver para controlar Google Chrome.

## Instalación

Clonar el repositorio y abrir una terminal en su carpeta.

Crear un entorno virtual:

```bash
python -m venv .venv
```

Activarlo:

**Windows (PowerShell):**
```powershell
.venv\Scripts\Activate.ps1
```

**Windows (CMD):**
```cmd
.venv\Scripts\activate.bat
```

**macOS / Linux:**
```bash
source .venv/bin/activate
```

Instalar las dependencias:

```bash
python -m pip install -r requirements.txt
```

## Ejecución de las pruebas

Ejecutar todos los tests:

```bash
python -m pytest -v
```

Ejecutar únicamente las pruebas de interfaz:

```bash
python -m pytest tests/ui -v
```

Ejecutar únicamente las pruebas de API:

```bash
python -m pytest tests/api -v
```

Generar el reporte HTML:

```bash
python -m pytest -v --html=reports/reporte.html --self-contained-html
```

## Reportes y evidencias

- `reports/reporte.html`: reporte HTML con resultados y duración de las pruebas.
- `reports/evidencias/`: capturas de pantalla generadas cuando falla una prueba de interfaz.
- `reports/ejecucion.log`: registro de eventos de ejecución.

## Credenciales de práctica

Para SauceDemo:

- Usuario: `standard_user`
- Contraseña: `secret_sauce`

Son credenciales públicas de demostración. No utilizar contraseñas personales.

## Resultados de validación

En la última ejecución completa se obtuvieron:

- 11 pruebas ejecutadas.
- 11 pruebas aprobadas.
- 0 pruebas fallidas.
## Autor

Proyecto académico de Automation Testing.