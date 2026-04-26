from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
import time

class ExpediaSearch():
    def search_lax(self):
        driver = webdriver.Firefox()
        driver.maximize_window()
        driver.get("https://www.expedia.com")
        wait = WebDriverWait(driver, 15)
        CHECK_IN_DATE = "Nov 15, 2024"
        CHECK_OUT_DATE = "Nov 20, 2024"

        try:
            # Select Flights Tab
            wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "a[aria-controls='search_form_product_selector_flights']"))).click()

            # Leaving From (DCA)
            wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "button[data-stid='origin_select-menu-trigger']"))).click()
            origin_input = wait.until(EC.visibility_of_element_located((By.ID, "origin_select")))
            origin_input.send_keys("DCA")
            time.sleep(1)
            origin_input.send_keys(Keys.ENTER)

            # Going To (LAX)
            wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "button[data-stid='destination_select-menu-trigger']"))).click()
            dest_input = wait.until(EC.visibility_of_element_located((By.ID, "destination_select")))
            dest_input.send_keys("LAX")
            time.sleep(1)
            dest_input.send_keys(Keys.ENTER)

            # Date Selection
            date_picker = wait.until(
                EC.element_to_be_clickable((By.CSS_SELECTOR, "button[data-stid='uitk-date-selector-input1-default']")))
            date_picker.click()








        finally:
            time.sleep(5)
            driver.quit()

if __name__ == "__main__":
    expedia = ExpediaSearch()
    expedia.search_lax()