from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
from selenium.common import TimeoutException


class BasePage:
    WAIT_TIME = 10

    def __init__(self, driver):
        self.driver = driver

    def open_url(self, url):
        self.driver.get(url)

    def wait_for_element_visible(self, locator):
        return WebDriverWait(self.driver, self.WAIT_TIME).until(
            EC.visibility_of_element_located(locator)
        )

    def wait_for_element_clickable(self, locator):
        return WebDriverWait(self.driver, self.WAIT_TIME).until(
            EC.element_to_be_clickable(locator)
        )

    def wait_for_url_contains(self, url_part):
        WebDriverWait(self.driver, self.WAIT_TIME).until(
            EC.url_contains(url_part)
        )

    def click_element(self, locator):
        element = self.wait_for_element_clickable(locator)
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
        self.driver.execute_script("arguments[0].click();", element)

    def set_text(self, locator, text):
        element = self.wait_for_element_visible(locator)
        element.clear()
        element.send_keys(text)

    def get_current_url(self):
        return self.driver.current_url

    def is_element_visible(self, locator):
        return self.wait_for_element_visible(locator).is_displayed()
    
    def wait_for_element_invisible(self, locator):
        return WebDriverWait(self.driver, self.WAIT_TIME).until(
        EC.invisibility_of_element_located(locator)
    )

    def is_element_not_visible(self, locator):
        try:
            return self.wait_for_element_invisible(locator)
        except TimeoutException:
            return False