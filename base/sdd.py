from traceback import print_stack
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import (
    NoSuchElementException,
    ElementNotVisibleException,
    ElementNotSelectableException,
    TimeoutException
)


class SeleniumDriver:
    # Constructor to initialize the driver instance
    def __init__(self, driver):
        self.driver = driver

    # Method to get the appropriate Selenium locator type
    def getByType(self, locatorType):
        locatorType = locatorType.lower()
        if locatorType == 'id':
            return By.ID
        elif locatorType == 'name':
            return By.NAME
        elif locatorType == 'xpath':
            return By.XPATH
        elif locatorType == 'class':
            return By.CLASS_NAME
        elif locatorType == 'css':
            return By.CSS_SELECTOR
        elif locatorType == 'link':
            return By.LINK_TEXT
        elif locatorType == 'tag':
            return By.TAG_NAME
        else:
            print(f"Locator Type '{locatorType}' not correct or supported")
            return False

    # Method to find and return a single element using the given locator and locator type
    def getElement(self, locator, locatorType='id'):
        element = None
        try:
            byType = self.getByType(locatorType)
            if byType:
                element = self.driver.find_element(byType, locator)
            else:
                print(f"Cannot find element. Invalid locator type: {locatorType}")
        except Exception:
            print(f"Element not found with locator: {locator} and locatorType: {locatorType}")
            print_stack()
        return element

    # Method to find and return a list of elements matching the locator and locator type
    def getElements(self, locator, locatorType='id'):
        elements = []
        try:
            byType = self.getByType(locatorType)
            if byType:
                elements = self.driver.find_elements(byType, locator)
                print(f"{len(elements)} elements found with locator: {locator} and locatorType: {locatorType}")
            else:
                print(f"Cannot find elements. Invalid locator type: {locatorType}")
        except Exception:
            print(f"Elements not found with locator: {locator} and locatorType: {locatorType}")
            print_stack()
        return elements

    # Method to click on element
    def elementClick(self, locator, locatorType='id'):
        try:
            element = self.getElement(locator, locatorType)
            if element:
                element.click()
                print(f"Element clicked with locator: {locator} and locatorType: {locatorType}")
            else:
                print(f"Element not found to click with locator: {locator} and locatorType: {locatorType}")
        except Exception:
            print(f"Element Click Error for locator: {locator} and locatorType: {locatorType}")
            print_stack()

    # Method to send keys to an element
    def sendKeys(self, data, locator, locatorType='id'):
        try:
            element = self.getElement(locator, locatorType)
            if element:
                element.send_keys(data)
                print(f"Sent data '{data}' to element with locator: {locator} and locatorType: {locatorType}")
            else:
                print(f"Element not found to send keys with locator: {locator} and locatorType: {locatorType}")
        except Exception:
            print(f"Cannot send data on element with locator: {locator} and locatorType: {locatorType}")
            print_stack()

    # Method to click on an element if it's present
    def clickElement(self, locator, locatorType='id'):
        try:
            element = self.getElement(locator, locatorType)
            if element:
                element.click()
                print(f"Element clicked with locator: {locator} and locatorType: {locatorType}")
            else:
                print(f"Element not present for clicking with locator: {locator} and locatorType: {locatorType}")
        except Exception:
            print(f"Error clicking element with locator: {locator} and locatorType: {locatorType}")
            print_stack()

    # Method to extract and return the text from an element
    def getElementText(self, locator, locatorType='id'):
        element_text = ''
        try:
            element = self.getElement(locator, locatorType)
            if element:
                element_text = element.text
                if not element_text:
                    print(f"Element with locator: {locator} and locatorType: {locatorType} has no text")
            else:
                print(f"Element not found for getting text with locator: {locator} and locatorType: {locatorType}")
        except Exception:
            print(f"Element Text Error for locator: {locator} and locatorType: {locatorType}")
            print_stack()
        return element_text

    # Method to check if an element is present on the page
    def isElementPresent(self, locator, locatorType='id'):
        try:
            byType = self.getByType(locatorType)
            if byType:
                element = self.driver.find_element(byType, locator)
                return element is not None
            else:
                print(f"Invalid locator type: {locatorType}")
                return False
        except NoSuchElementException:
            # Element not found
            return False
        except Exception:
            print(f"Exception occurred while checking element presence with locator: {locator} and locatorType: {locatorType}")
            print_stack()
            return False

    # Method to check presence via find_elements (more efficient if many elements)
    def elementPresenceCheck(self, locator, locatorType='id'):
        try:
            byType = self.getByType(locatorType)
            if byType:
                elementList = self.driver.find_elements(byType, locator)
                if len(elementList) > 0:
                    print("Element is present")
                    return True
                else:
                    print("Element is not present")
                    return False
            else:
                print(f"Invalid locator type: {locatorType}")
                return False
        except Exception:
            print("Exception in elementPresenceCheck")
            print_stack()
            return False

    # Method to wait for an element to be clickable and return it
    def waitForElement(self, locator, locatorType='id', timeout=10, pollFrequency=0.5):
        element = None
        try:
            byType = self.getByType(locatorType)
            if not byType:
                print(f"Invalid locator type: {locatorType}")
                return None
            print(f"Waiting for maximum {timeout} seconds for element to be clickable")
            wait = WebDriverWait(
                self.driver,
                timeout,
                poll_frequency=pollFrequency,
                ignored_exceptions=[
                    NoSuchElementException,
                    ElementNotVisibleException,
                    ElementNotSelectableException
                ]
            )
            element = wait.until(EC.element_to_be_clickable((byType, locator)))
            print("Element appeared on the page and is clickable")
        except TimeoutException:
            print("Timeout waiting for element to be clickable")
        except Exception as e:
            print("Element not appeared or not clickable within timeout")
            print_stack()
            print(f"Exception message: {e}")
        return element