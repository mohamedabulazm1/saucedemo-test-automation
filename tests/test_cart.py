from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

ADD_BACKPACK = (By.ID, "add-to-cart-sauce-labs-backpack")
REMOVE_BACKPACK = (By.ID, "remove-sauce-labs-backpack")
CART_BADGE = (By.CLASS_NAME, "shopping_cart_badge")


def test_add_product_to_cart(logged_in_driver):
    driver = logged_in_driver
    wait = WebDriverWait(driver, 10)
    wait.until(EC.element_to_be_clickable(ADD_BACKPACK)).click()
    badge = wait.until(EC.visibility_of_element_located(CART_BADGE))
    assert badge.text == "1"


def test_remove_product_from_cart(logged_in_driver):
    driver = logged_in_driver
    wait = WebDriverWait(driver, 10)
    wait.until(EC.element_to_be_clickable(ADD_BACKPACK)).click()
    wait.until(EC.element_to_be_clickable(REMOVE_BACKPACK)).click()
    wait.until(EC.invisibility_of_element_located(CART_BADGE))
    assert len(driver.find_elements(*CART_BADGE)) == 0
