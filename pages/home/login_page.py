from base.selenium_driver import SeleniumDriver
import utilities.custom_logger as cl
import logging
from base.basepage import BasePage

#import time


class LoginPage(BasePage):
    log = cl.customLogger(logging.DEBUG)



    def __init__(self, driver):
        super().__init__(driver)
        self.driver = driver


    # Locators
    _login_link = "commit"
    _email_field = "email"
    _password_field = "login-password"
    _login_button = "login"

    def clickLoginLink(self):
        self.elementClick(self._login_link, locatorType="link")

    def enterEmail(self, email):
        self.sendKeys(email, self._email_field)

    def enterPassword(self, password):
        self.sendKeys(password, self._password_field)


    def clickLoginButton(self):
        self.elementClick(self._login_button, locatorType="ID")

    def login(self, email, password):
        self.enterEmail(email)

        self.enterPassword(password)
        self.clickLoginButton()

        # time.sleep(3)
    def verifyLoginSuccessful(self):
        id_locator = "email"
        result = self.isElementPresent(id_locator, locatorType="id")
        return result

    def verifyLoginFailed(self):
        id_locator = "login-password"
        result = self.isElementPresent(id_locator, locatorType="id")
        return result

    def verifyLoginTitle(self):
        return self.verifyPageTitle("Login")

            # def clearFields(self):
        #     emailField = self.getElement(locatorType=self._email_field)
        #     emailField.clear()
        #     passwordField = self.getElement(locatorType=self._password_field)
        #     passwordField.clear()








