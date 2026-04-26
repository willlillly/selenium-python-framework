from selenium import webdriver
from selenium.webdriver.common.by import By
import time

class Screenshots():

    def test(self):
        baseUrl = "https://sso.teachable.com/secure/42299/identity/login/password?force=true"
        driver = webdriver.Firefox()
        driver.maximize_window()
        driver.get(baseUrl)
        driver.implicitly_wait(3)

        #driver.find_element(By.LINK_TEXT, "Login").click()
        driver.find_element(By.ID, "email").send_keys("abc@email.com")
        driver.find_element(By.ID, "password").send_keys("abc")
        driver.find_element(By.NAME, "commit").click()
        self.takeScreenshot(driver)




    def takeScreenshot(self, driver):
        """
        Takes screenshot of the current Webpage
        :param driver
        return
        """

        fileName = str(round(time.time() * 1000)) + ".png"
        screenshotDirectory = "/Users/Will/Documents/PycharmProjects/LetscodeIt/advanced"
        destinationFile = screenshotDirectory + fileName

        try:
            driver.save_screenshot(destinationFile)
            print("Screenshot saved to directory --> :: " + destinationFile)
        except NotADirectoryError:
            print("Not a directory issue")



ff = Screenshots()
ff.test()