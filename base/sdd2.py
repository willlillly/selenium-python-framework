from xml.sax.xmlreader import Locator

from traceback import print_stack
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import *


class SeleniumDriver:
    # Constructor to initialize the driver instance
    def __init__(self, driver):
        self.driver = driver

    # Method to get the appropriate Selenium locator type
    def getByType(self, locatorType):
        LocatorType = locatorType.lower()
        if LocatorType == 'id':
            return By.ID
        elif LocatorType == 'name':
            return By.NAME
        elif LocatorType == 'xpath':
            return By.XPATH
        elif LocatorType == 'class':
            return By.CLASS_NAME
        elif LocatorType == 'css':
            return By.CSS_SELECTOR
        elif LocatorType == 'link':
            return By.LINK_TEXT
        elif LocatorType == 'tag':
            return By.TAG_NAME
        else:
            # Print error message if an unsupported or incorrect locator type is passed
            print("Locator Type " + LocatorType + " not Correct or Supported")
        return False

    # Method to find and return a single element using the given locator and locator type
    def GetElement(self, locator, locatorType='id'):
        element = None
        try:
            LocatorType = locatorType.lower()
            ByType = self.getByType(LocatorType)
            element = self.driver.find_element(ByType, locator)
            return element
        except:
            # Return None if the element is not found or any error occurs
            return element

    # Method to find and return a list of elements matching the locator and locator type
    def getElements(self, locator, locatorType="id"):
        elements = None
        try:
            locatorType = locatorType.lower()
            ByType = self.getByType(locatorType)
            element = self.driver.find_elements(ByType, locator)
            print("Elements found")
        except:
            print("Elements Error!")
        return element

    def elementClick(self, locator, LocatorType='id'):
        try:
            element = self.getElement(locator, LocatorType)
            element.click()
            print("Element clicked" + locator + " locatorType=" + LocatorType)
        except:
            print("Element Click Error!")
            print_stack()



    def sendKeys(self, data,  locator, LocatorType='id'):
        try:
            element = self.GetElement(locator, LocatorType)
            element.sendKey(data)
            print("send data on element with locator: " + locator +
                  " locatorType=" + LocatorType)
        except:
            print(" can not can not send data on element!")
            print_stack()







    # Method to click on an element if it's present
    def ClickElement(self, locator, LocatorType='id'):
        try:
            Get_Element = self.GetElement(locator, LocatorType)
            if Get_Element is not None or False:
                Get_Element.click()
                print('Element Clicked')
            else:
                pass
        except:
            pass

    # Method to extract and return the text from an element
    def GetElementText(self, locator, LocatorType='id'):
        Element_text = ''
        try:
            Get_Element = self.GetElement(Locator, LocatorType)
            if Get_Element is not None or False:
                Element_text = Get_Element.text
            else:
                print("Element does not have any text")
        except:
            print('Element Error!')
        return Element_text

    # Method to extract text from multiple elements and return a list of their texts
    # def GetElementlistofText(self, Locator, LocatorType='id'):
    #     list_of_Text = []
    #     try:
    #         ElementlistofText = self.GetElements(Locator, LocatorType)
    #         for elements in ElementlistofText:
    #             if elements not in [None, False]:
    #                 text_elements = elements.text
    #                 list_of_Text.append(text_elements)
    #             else:
    #                 print("Element list not exist!")
    #     except:
    #         print('Element error!')
    #     return list_of_Text

    # Method to retrieve the value of a specific attribute from an element
    # def GetElementAttribute(self, Locator, LocatorType='id', attribute='class'):
    #     attribute_value = None
    #     try:
    #         Element = self.GetElement(Locator, LocatorType)
    #         if Element not in [None, False]:
    #             attribute_value = Element.get_attribute(attribute)
    #         else:
    #             print("Value of attribute does not exist")
    #     except:
    #         print('Value of attribute has error')
    #     return attribute_value
    #
    # # Method to get a list of attribute values for multiple elements
    # def GetElementlistofattribute(self, locator, LocatorType='id', attribute='class'):
    #     list_of_attribute = []
    #     try:
    #         elements = self.GetElements(Locator, LocatorType)
    #         for element in elements:
    #             if element not in [None, False]:
    #                 attribute_value = element.get_attribute(attribute)
    #                 list_of_attribute.append(attribute_value)
    #             else:
    #                 print('list of attribute value is empty')
    #     except:
    #         print('list of attribute value error')
    #     return list_of_attribute

    # Method to check if an element is present on the page
    def isElementPresent(self, byType, locator):
        try:
            element = self.driver.find_element(byType, locator)
            if element is not None:
                return True
            else:
                print("Element is not present")
                return False
        except:
            print("Element is not present")
            return False

    def elementPresenceCheck(self, locator, byType):
        try:
            elementList = self.driver.find_elements(byType, locator)
            if len(elementList) > 0:
                print("Element is present")
                return True
            else:
                print("Element is not present")
                return False

        except:
            print("Element is not present")
            return False


    def waitForElement(self, locator, locatorType="id",
                       timeout=10, pollFrequency=0.5):
        element = None
        try:
            byType = self.getByType(locatorType)
            print("Waiting for maximum :: " + str(timeout) +
                  " :: seconds for element to be clickable")
            wait = WebDriverWait(
                self.driver, timeout, poll_frequency=pollFrequency,
                ignored_exceptions=[NoSuchElementException,
                                    ElementNotVisibleException,
                                    ElementNotSelectableException]
            )
            element = wait.until(EC.element_to_be_clickable((byType, Locator)))
            print("Element appeared on the page and is clickable")
        except Exception as e:
            print("Element not appeared on the page or not clickable within timeout")
            print_stack()
            print(f"Exception message: {e}")
        return element

    def getElement(self, locator, LocatorType):
        pass

    def GetElements(GetElementlistofattribute, Locator, LocatorType):
        pass