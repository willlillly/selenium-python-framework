from tests.courses.register_courses_page import RegisterCoursesPage
from utilities.teststatus import StatusVerifier
import unittest, pytest
from ddt import ddt, data, unpack

@pytest.mark.usefixtures("oneTimeSetUp", "setUp")
@ddt
class RegisterCoursesTests(unittest.TestCase):

    @pytest.fixture(autouse=True)
    def objectSetup(self, setUp, request):  # Add 'request' here
        """
        Pull the driver from the Class level
        """
        self.driver = request.node.cls.driver

        self.courses = RegisterCoursesPage(self.driver)
        self.ts = StatusVerifier(self.driver)

    @pytest.mark.parametrize("courseName, ccNum, ccExp, ccCVV", [
        ("JavaScript for beginners", "10", "1220", "10"),
        ("Learn Python 3 from scratch", "20", "1220", "20")
    ])
    @unpack
    def test_invalidEnrollment(self, courseName, ccNum, ccExp, ccCVV):
        self.courses.enterCourseName(courseName)

        # Note: In newer Selenium, use .find_element(By.XPATH, "...")
        # instead of the deprecated .find_element_by_xpath
        self.driver.find_element("xpath", "//a[@class='navbar-brand header-logo']").click()

        import time
        time.sleep(2)

        self.courses.selectCourseToEnroll(courseName)
        self.courses.enrollCourse(num=ccNum, exp=ccExp, cvv=ccCVV)
        result = self.courses.verifyEnrollFailed()

        self.ts.markFinal("test_invalidEnrollment", result,
                          "Enrollment Failed Verification")

        self.driver.find_element("xpath", "//a[@class='navbar-brand header-logo']").click()



