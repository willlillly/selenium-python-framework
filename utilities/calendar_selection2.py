from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
import time


class CalendarSelection():

    def test1(self):
        baseUrl = "http://www.expedia.com"
        driver = webdriver.Firefox()
        driver.maximize_window()
        driver.get(baseUrl)
        driver.implicitly_wait(10)

        # Click flights tab
        flight_tab = WebDriverWait(driver, 20).until(
            EC.element_to_be_clickable((By.XPATH,
                                        "//span[text()='Flights'] | //a[contains(@aria-controls, 'search_form_product_selector_flights')]"))
        )

        # Click the tab
        flight_tab.click()
        # Find departing field



        departing_trigger = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.XPATH,
                                        "//*[@id='origin_select']"))
        )
        departing_trigger.click()

        # 2. Locate the actual input field (often appears after clicking the trigger)
        origin_input = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.XPATH,
                                        "//input[contains(@id, 'origin_select')] | //input[@placeholder='Where are you leaving from?'] | //input[contains(@data-stid, 'origin')]"))
        )

        # 3. Input "DCA" and press Enter
        origin_input.send_keys("DCA")
        origin_input.send_keys(Keys.ENTER)
        # Expedia website has changed the DOM after the lecture was made
        # Updated new xpath
        #dateToSelect = driver.find_element(By.XPATH,
            #                               "(//div[@class='datepicker-cal-month'])[1]//button[text()='30']")
        # Click the date
        #dateToSelect.click()

        time.sleep(3)
        driver.quit()




ff = CalendarSelection()
ff.test1()