import utilities.custom_logger as cl
import logging
from base.basepage import BasePage


class RegisterCoursesPage(BasePage):

    log = cl.customLogger(logging.DEBUG)

    def __init__(self, driver):
        super().__init__(driver)
        self.driver = driver






""" Locators """

_search_boxes = "search-courses"
_course = "//h4[contains(text(),'JavaScript for beginners')]"
_all_courses = "//div[contains(@class,'row all-courses')]"
_enroll_button = "/html/body/div[1]/div[2]/div[2]/div/div/div/div[2]/div[3]/button"
_cc_num = "card-number"
_cc_exp = "card-expiry"
_cc_cvv = "card-cvc"
_submit_enroll = "(//div[@class='row'])[1]"
_enroll_error_message = "//li[@class='card-no text-danger']//span[1]"
_All_Courses = "/html[1]/body[1]/div[1]/div[2]"


###

def enterCourseName(self,name):
    self.sendKeys(name, locator=self._search_box)

def selectAllCourses(self):
    self.sendKeys(self._All_Courses, locator="xpath")

def selectCourseToEnroll(self,fullCourseName):
    self.elementClick(locator=self._course.format(fullCourseName), locatorType="xpath")

def click_enroll_button(self):
    self.elementClick(locator=_enroll_button)

def enterCardNum(self,num):
    self.sendKeys(num, locator=self._cc_num)

def enterCardExp(self,exp):
    self.sendKeys(exp, locator=self._cc_exp)


def enterCardCVV(self,cvv):
    self.sendKeys(cvv, locator=self._cc_cvv)


def clickEnrollSubmitButton(self):
    self.sendKeys(self._submit_enroll, locator="xpath")

def enterCreditCardInformation(self, num, exp, cvv):
    self.enterCardNum(num)
    self.enterCardExp(exp)
    self.enterCardCVV(cvv)


def enrollCourses(self, num="", exp="", cvv=""):
    self.click_enroll_button()
    self.webScroll(direction="down")
    self.enterCreditCardInformation(num, exp, cvv)
    self.clickEnrollSubmitButton()

def verifyEnrollFailed(self):
    messageElement = self.waitForElement(locator=self._enroll_error_message, locatorType="xpath")
    result = self.isElementDiplayed(messageElement)
    return result



