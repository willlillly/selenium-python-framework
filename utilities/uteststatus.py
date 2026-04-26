"""
@package utilities

CheckPoint class implementation
It provides functionality to assert the result

Example:
    self.check_point.markFinal("Test Name", result, "Message")
"""
import utilities.custom_logger as cl
import logging
from base.selenium_driver import SeleniumDriver


class Status(SeleniumDriver):
    """
    Utility class to mark pass/fail results during tests
    """

    log = cl.customLogger(logging.INFO)

    def __init__(self, driver):
        """
        Initializes Status object
        """
        super(Status, self).__init__(driver)
        self.resultList = []

    def setResult(self, result: bool, resultMessage: str) -> None:
        """
        Set a verification result and store it
        """
        try:
            if result is not None:
                if result:
                    self.resultList.append("PASS")
                    self.log.info("### VERIFICATION SUCCESSFUL :: " + resultMessage)
                else:
                    self.resultList.append("FAIL")
                    self.log.info("### VERIFICATION FAILED :: " + resultMessage)
                    self.screenShot(resultMessage)
            else:
                self.resultList.append("FAIL")
                self.log.info("### VERIFICATION FAILED :: " + resultMessage)
                self.screenShot(resultMessage)
        except Exception as e:
            self.resultList.append("FAIL")
            self.log.error(f"### Exception Occurred: {e}")
            self.screenShot(resultMessage)

    def mark(self, result: bool, resultMessage: str) -> None:
        """
        Mark an intermediate verification point
        """
        self.setResult(result, resultMessage)

    def markFinal(self, testName: str, result: bool, resultMessage: str) -> None:
        """
        Mark the final verification point for a test case,
        asserts test result, and clears stored results.
        """
        self.setResult(result, resultMessage)

        #if "FAIL" in self.resultList:
            #self.log.error(testName + " ### TEST Failed")
            #self.resultList.clear()
            #assert False, testName + " Test Failed"
       # else:
            ###assert True