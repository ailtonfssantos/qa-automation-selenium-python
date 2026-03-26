from selenium.webdriver.common.by import By

def test_products_visible(driver):

    driver.get("https://www.saucedemo.com/")

    driver.find_element(By.ID, "user-name").send_keys("standard_user")
    driver.find_element(By.ID, "password").send_keys("secret_sauce")
    driver.find_element(By.ID, "login-button").click()

    products = driver.find_elements(By.CLASS_NAME, "inventory_item")
    
    assert len(products) > 0