from pages.login_page import LoginPage
from config.config import BASE_URL, USERNAME, PASSWORD

def test_login_success(driver):

    driver.get(BASE_URL)

    login = LoginPage(driver)

    login.enter_username(USERNAME)
    login.enter_password(PASSWORD)
    login.click_login()

    assert "inventory" in driver.current_url