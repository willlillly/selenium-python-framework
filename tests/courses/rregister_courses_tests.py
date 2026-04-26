from pages.courses.rregister_courses_page import RegisterCoursesPage
from utilities.uteststatus import Status
import unittest
import pytest
from selenium import webdriver
import time




class RegisterCoursesTests(unittest.TestCase):


    @pytest.fixture(autouse=True)
    def objectSetup(self, oneTimeSetUp):


        self.courses = RegisterCoursesPage(self.driver)
        self.ts = Status(self.driver)

    @pytest.mark.run(order=0)
    def testRegisterCourses(self):
        self.courses.signIN("sign-In")
        self.courses.enterE0ail("test@email.com")
        self.courses.enterP0ssword("abcabc")
        self.courses.clickL0ginButton()

        time.sleep(3)

        self.courses.selectAllCourses("all_courses")
        self.courses.search()

        self.courses.selectCourseToEnroll("JavaScript for beginners")
        self.courses.enrollCourse(num="10", exp="1028", cvv="10")

        #self.courses.enrollCourse(num="10", exp="1028", cvv="10")
        result = self.courses.verifyEnrollFailed()
        self.ts.markFinal("test_invalidEnrollment", result,
                          "Enrollment Failed Verification")

    #@pytest.mark.run(order=1)
    #def test_invalidEnrollment(self):

       # self.courses.selectAllCourses("course-list")
        #@self.courses.enterCourseName("JavaScript")
        #self.courses.selectCourseToEnroll("JavaScript for beginners")
        #self.courses.enrollCourse(num="10", exp="1028", cvv="10")
        #result = self.courses.verifyEnrollFailed()
        #self.ts.markFinal("test_invalidEnrollment", result,
                          #"Enrollment Failed Verification")



