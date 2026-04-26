import unittest
from tests.home.login_tests import LoginTests
from tests.courses.register_courses_csv_data import RegisterCoursesCSVDataTests

# 1. Get all tests from the test classes
# Fixed typo: loadTestFromTestCAse -> loadTestsFromTestCase
loader = unittest.TestLoader()
tc1 = loader.loadTestsFromTestCase(LoginTests)
tc2 = loader.loadTestsFromTestCase(RegisterCoursesCSVDataTests)

# 2. Create a test suite combining all test classes
smoke_test = unittest.TestSuite([tc1, tc2])

# 3. Run the suite
unittest.TextTestRunner(verbosity=2).run(smoke_test)