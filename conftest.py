import pytest
import json
from pathlib import Path
from appium import webdriver
from appium.options.common.base import AppiumOptions
from selenium.common.exceptions import InvalidSessionIdException

# FIXTURE: DRIVER (SETUP + TEARDOWN)
@pytest.fixture(scope="function")
def driver():
    """Inicializa e encerra a sessão Appium para cada teste."""
    options = AppiumOptions()
    options.load_capabilities({
        "platformName": "Android",
        "appium:deviceName": "emulator-5554",
        "appium:automationName": "UiAutomator2",
        "appium:appPackage": "com.saucelabs.mydemoapp.android",
        "appium:appActivity": "com.saucelabs.mydemoapp.android.view.activities.SplashActivity"
    })

    driver = webdriver.Remote("http://127.0.0.1:4723", options=options)
    yield driver

    # --- TEARDOWN PHASE ---
    print("\nQuitting driver...")
    try:
        driver.quit()
    except InvalidSessionIdException:
        print("Sessão Appium já encerrada — ignorando.")


# FIXTURE: CAPABILITIES (opcional)
@pytest.fixture(scope="session")
def load_capabilities():
    """Lê o JSON de capabilities e retorna como dicionário."""
    json_path = Path(__file__).parent / "data" / "capabilities.json"
    with open(json_path, "r", encoding="utf-8") as f:
        return json.load(f)


# FIXTURE: TEST DATA
@pytest.fixture(scope="session")
def test_data():
    """Lê o JSON de dados de teste e retorna como dicionário."""
    json_path = Path(__file__).parent / "data" / "data.json"
    with open(json_path, "r", encoding="utf-8") as f:
        return json.load(f)
