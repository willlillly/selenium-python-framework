from tests.courses.register_courses_page import RegisterCoursesPage
from utilities.teststatus import StatusVerifier
import unittest
import pytest

@pytest.mark.usefixtures("oneTimeSetUp", "setUp")
class RegisterCoursesTests(unittest.TestCase):

    @pytest.fixture(autouse=True)
    def objectSetup(self, oneTimeSetUp):
        self.courses = RegisterCoursesPage(self.driver)
        self.ts = StatusVerifier(self.driver)

    @pytest.mark.run(order=1)
    def test_invalidEnrollment(self):
        self.courses.enterCourseName("JavaScript")
        self.courses.selectCourseToEnroll("JavaScript for beginners")
        self.courses.enrollCourse(num="1234 5678 9012 3456", exp="1220", cvv="444", zip="12345")
        result = self.courses.verifyEnrollFailed()
        self.ts.markFinal("test_invalidEnrollment", result,
                          "Enrollment Failed Verification")


    @pytest.mark.run(order=0)
    def testRegisterCourses(self):
        self.courses.signIN("sign-In")
        self.courses.enterE0ail("test@email.com")
        self.courses.enterP0ssword("abcabc")
        self.courses.clickL0ginButton()



        self.courses.selectAllCourses("all_courses")
        self.courses.search()

        self.courses.selectCourseToEnroll("JavaScript for beginners")
        self.courses.enrollCourse(num="10", exp="1028", cvv="10")

        # self.courses.enrollCourse(num="10", exp="1028", cvv="10")
        result = self.courses.verifyEnrollFailed()
        self.ts.markFinal("test_invalidEnrollment", result,
                              "Enrollment Failed Verification")