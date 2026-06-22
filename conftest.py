import pytest
from selenium import webdriver

from data import BrowserName
from helpers import create_user, delete_user


def pytest_addoption(parser):
    parser.addoption(
        '--browser',
        default=BrowserName.CHROME,
        choices=[BrowserName.CHROME, BrowserName.FIREFOX]
    )


@pytest.fixture
def driver(request):
    browser_name = request.config.getoption('--browser')

    if browser_name == BrowserName.CHROME:
        driver = webdriver.Chrome()
    else:
        driver = webdriver.Firefox()

    driver.maximize_window()
    yield driver
    driver.quit()


@pytest.fixture
def user():
    response, user_data = create_user()
    access_token = response.json()['accessToken']

    yield user_data

    delete_user(access_token)