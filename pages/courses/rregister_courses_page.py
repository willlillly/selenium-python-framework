import utilities.custom_logger as cl
import logging
from base.basepage import BasePage


class RegisterCoursesPage(BasePage):

    log = cl.customLogger(logging.DEBUG)

    def __init__(self, driver):
        super().__init__(driver)
        self.driver = driver

    ################
    ### Locators ###
    ################
    _search_box = "search"  # id for the search box
    _java_search = "//h4[normalize-space(text())='JavaScript for beginners']"  # id for the input where you want to type "java" # assumed id
    _course = "course-list"
    _all_courses = "//a[normalize-space()='ALL COURSES']"  # assuming class name
    _enroll_button = "//button[@class='dynamic-button btn btn-default btn-lg btn-enroll']"   # assuming id
    _cc_num = "card-number"                   # assuming id
    _cc_exp = "card-expiry"                    # assuming id
    _cc_cvv = "card-cvc"                   # assuming id
    _submit_enroll = "//div[@id='new_card']//button[contains(text(),'Enroll in Course')]"
    _enroll_error_message = "//div[@id='new_card']//div[contains(text(),'The card number is not a valid credit card number.')]"
    _sign_In = "//a[normalize-space()='Sign In']"
    _login_link = "commit"
    _email_field = "email"
    _password_field = "login-password"
    _login_button = "login"

    _search_button = "//button[@type='submit']"

    ############################
    ### Element Interactions ###
    ############################

    def clickL0ginLink(self):
        self.elementClick(self._login_link, locatorType="link")

    def enterE0ail(self, email):
        self.sendKeys(email, self._email_field)

    def enterP0ssword(self, password):
        self.sendKeys(password, self._password_field)

    def clickL0ginButton(self):
        self.elementClick(self._login_button, locatorType="ID")

    def login(self, email, password):
        self.enterE0ail(email)

        self.enterP0ssword(password)
        self.clickL0ginButton()

    def search(self,name="java"):
        # Click on the search box with id stored in _search_box
        self.elementClick(self._search_box, locatorType="id")
        # Send keys "java" to the element identified by _java_search with locatorType id
        self.sendKeys(name, locator=self._search_box, locatorType="id")

    def signIN(self, name=None):
        # If you want to select All Courses by clicking an element with class name "_all_courses":
        self.elementClick(locator=self._sign_In, locatorType="xpath")

    def enterCourseName(self, search):

        self.sendKeys(search, self._search_box)


    def selectAllCourses(self, name=None):

        # If you want to select All Courses by clicking an element with class name "_all_courses":
        self.elementClick(locator=self._all_courses, locatorType="xpath")


    def selectCourseToEnroll(self, fullCourseName):
        self.elementClick(locator=self._course.format(fullCourseName), locatorType="xpath")
        self.elementClick(locator=self._java_search, locatorType="xpath")


    def clickOnEnrollButton(self):
        self.elementClick(locator=self._enroll_button, locatorType="xpath")

    def enterCardNum(self, num):
        self.sendKeys(num, locator=self._cc_num, locatorType="id")

    def enterCardExp(self, exp):
        self.sendKeys(exp, locator=self._cc_exp, locatorType="id")

    def enterCardCVV(self, cvv):
        self.sendKeys(cvv, locator=self._cc_cvv, locatorType="id")

    def clickEnrollSubmitButton(self):
        self.elementClick(locator=self._submit_enroll, locatorType="xpath")  # fixed from sendKeys to elementClick

    def enterCreditCardInformation(self, num, exp, cvv):
        self.enterCardNum(num)
        self.enterCardExp(exp)
        self.enterCardCVV(cvv)

    def enrollCourse(self, num="", exp="", cvv=""):
        self.clickOnEnrollButton()
        self.webScroll(direction="down")
        self.enterCreditCardInformation(num, exp, cvv)
        self.clickEnrollSubmitButton()

    def verifyEnrollFailed(self):
        messageElement = self.waitForElement(self._enroll_error_message, locatorType="xpath")
        result = self.isElementDisplayed(element=messageElement)
        return result