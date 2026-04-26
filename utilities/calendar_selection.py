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
        wait = WebDriverWait(driver, 20)

        # Click flights tab
        flight_tab = wait.until(EC.element_to_be_clickable((By.XPATH, "//a[contains(@aria-controls, 'search_form_product_selector_flights')]")))
        flight_tab.click()

        # Origin (DCA)
        wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "button[data-stid='origin_select-menu-trigger']"))).click()
        origin_input = wait.until(EC.visibility_of_element_located((By.ID, "origin_select")))
        origin_input.send_keys("DCA")
        time.sleep(1)
        # Select first result from dropdown
        wait.until(EC.element_to_be_clickable((By.XPATH, "//button[contains(@aria-label, 'Washington (DCA)')]"))).click()

        # Destination (LAX)
        wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "button[data-stid='destination_select-menu-trigger']"))).click()
        dest_input = wait.until(EC.visibility_of_element_located((By.ID, "destination_select")))
        dest_input.send_keys("LAX", Keys.ENTER)
        time.sleep(1)
        # Select first result from dropdown
        wait.until(EC.element_to_be_clickable((By.XPATH, "//button[contains(@aria-label, 'Los Angeles (LAX)')]"))).click()

        # Open Date Picker
        wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "button[data-stid='uitk-date-selector-input1-default']"))).click()

        def go_to_month(target_month_year):
            while True:
                headers = driver.find_elements(By.CSS_SELECTOR, "span.uitk-align-center.uitk-month-label")
                visible_months = [h.text for h in headers]
                if any(target_month_year in m for m in visible_months):
                    break
                # Click Next
                wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, 'button[data-stid="date-picker-paging-next"]'))).click()
                time.sleep(0.5)

        # Select Departure: April 4, 2026
        go_to_month("April 2026")
        wait.until(EC.element_to_be_clickable((By.XPATH, "//button[contains(@aria-label, 'Apr 4, 2026')]"))).click()

        # Select Return: Dec 5, 2026
        go_to_month("December 2026")
        wait.until(EC.element_to_be_clickable((By.XPATH, "//button[contains(@aria-label, 'Dec 5, 2026')]"))).click()

        # Apply Dates
        wait.until(EC.element_to_be_clickable((By.XPATH, "//button[@data-stid='apply-date-selector']"))).click()

        # Search
        wait.until(EC.element_to_be_clickable((By.ID, "search_button"))).click()

        time.sleep(10)
        driver.quit()

if __name__ == "__main__":
    expedia = ExpediaSearch()
    expedia.search_lax()