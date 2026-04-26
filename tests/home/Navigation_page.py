import utilities.custom_logger as cl
from pages.home.navigation_page import NavigationPage
import logging
from base.basepage import BasePage

class Navigation_Page(BasePage):

    log = cl.customLogger(logging.DEBUG)

    def __init__(self, driver):
        super().__init__(driver)
        self.driver = driver
        self.nav = NavigationPage(driver)

    # Locators
    _my_courses= "All Courses"
    _all_courses= "My Courses"
    _practice = "Practice"
    _user_setting_icon = "//div[@id='navbar']//span[text()='User Settings']"

    def navigateToAllCourses(self):
        self.elementCLick(locater=self._all_courses, locaterType="link")

    def navigateToMYCourses(self):
        self.elementCLick(locater=self._my_courses, locaterType="link")

    def navigateToPractice(self):
        self.elementCLick(locater=self._practice, locaterType="link")

    def navigateToUSerSettings(self):
        self.elementCLick(locater=self._user_setting_icon,locaterType="xpath")


    def clickLoginLink(self):
        self.elementClick(self._login_link, locatorType="link")

    def enterEmail(self, email):
        self.sendKeys(email, self._email_field)

    def enterPassword(self, password):
        self.sendKeys(password, self._password_field)

    def clickLoginButton(self):
        self.elementClick(self._login_button, locatorType="name")

    def login(self, email="", password=""):
        self.clickLoginLink()
        self.enterEmail(email)
        self.enterPassword(password)
        self.clickLoginButton()

    def verifyLoginSuccessful(self):
        result = self.isElementPresent("//*[@id='navbar']//span[text()='User Settings']",
                                       locatorType="xpath")
        return result

    def verifyLoginFailed(self):
        result = self.isElementPresent("//div[contains(text(),'Invalid email or password')]",
                                       locatorType="xpath")
        return result

    def clearFields(self):
        emailField = self.getElement(locator=self._email_field)
        emailField.clear()
        passwordField = self.getElement(locator=self._password_field)
        passwordField.clear()

