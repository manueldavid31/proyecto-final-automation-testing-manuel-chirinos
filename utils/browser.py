
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from pathlib import Path


def crear_driver():
    proyecto = Path(__file__).resolve().parent.parent
    chromedriver = proyecto / "drivers" / "chromedriver.exe"

    service = Service(executable_path=str(chromedriver))

    options = webdriver.ChromeOptions()
    options.binary_location = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
    options.add_argument("--start-maximized")
    options.add_argument("--disable-features=PasswordLeakDetection")

    options.add_experimental_option("prefs", {
        "credentials_enable_service": False,
        "profile.password_manager_enabled": False,
        "profile.password_manager_leak_detection": False
    })

    driver = webdriver.Chrome(service=service, options=options)
    return driver

