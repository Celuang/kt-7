import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By

GRID_URL = "http://localhost:4444/wd/hub"


@pytest.fixture(params=["chrome", "firefox"])
def driver(request):
    browser = request.param

    options = None

    if browser == "chrome":
        options = webdriver.ChromeOptions()
    elif browser == "firefox":
        options = webdriver.FirefoxOptions()

    driver = webdriver.Remote(
        command_executor=GRID_URL,
        options=options
    )

    yield driver
    driver.quit()


def test_google_title(driver):
    driver.get("https://www.google.com")
    assert "Google" in driver.title


def test_python_site(driver):
    driver.get("https://www.python.org")
    assert "Python" in driver.title