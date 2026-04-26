from selenium import webdriver
from selenium.webdriver.common.by import By
import time



class SwitchToWindow:

    def test(self):
        baseUrl = "https://www.letskodeit.com/practice"
        driver = webdriver.Firefox()
        driver.maximize_window()
        driver.get(baseUrl)


        #Find parent handle -> MAin Window
        parentHandle = driver.current_window_handle
        print("PArent HAndle: " + parentHandle)


        # Find open window button and click it
        driver.find_element(By.ID, "openwindow").click()
        time.sleep(2)


        # Find all handles, there should be two handles after clicing open window button
        handles = driver.window_handles


        # Switch to window  and search course
        for handle in handles:
            print("Handle:" + handle)
            if handle not in parentHandle:
                driver.switch_to.window(handle)
                print("Switch to window:: " + handle)
                searchBox = driver.find_element(By.XPATH, "//input[@placeholder='Search Course']")
                searchBox.send_keys("python")
                time.sleep(2)
                driver.close()
                break



        #  Switch back to parent HAndle.
        driver.switch_to.window(parentHandle)
        driver.find_element(By. ID, "name").send_keys("Test Successful")
















        #searchBox = driver.find_element(By.ID, "search-courses")
        #searchBox.send_keys("python")









ff = SwitchToWindow()
ff.test()