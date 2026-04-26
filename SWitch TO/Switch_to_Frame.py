from selenium import webdriver
from selenium.webdriver.common.by import By
import time



class SwitchToFrame:

    def test(self):
        baseUrl = "https://www.letskodeit.com/practice"
        driver = webdriver.Firefox()
        driver.maximize_window()
        driver.get(baseUrl)
        driver.execute_script("window.scrollBy(0, 1000);")



        # switch to frame using id

        driver.switch_to.frame("courses-iframe")


        time.sleep(2)


        # switch to frame using name



        # switch to frame using numbers


        # Search course

        searchBox = driver.find_element(By.XPATH, "//input[@id='search']")
        searchBox.send_keys("python")
        time.sleep(2)

        #  Switch back to the parent FRAME

        driver.switch_to.default_content()
        driver.execute_script("window.scrollBy(0, -1000);")
        time.sleep(2)

        driver.find_element(By.ID, "name").send_keys("Test Successful")
        driver.find_element(By.XPATH, "//input[@id='autosuggest']").send_keys("THANK YOU")


        #searchBox = driver.find_element(By.CSS_SELECTOR, "//iframe[@id='courses-iframe']")
        #searchBox.send_keys("python")







ff = SwitchToFrame()
ff.test()