from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
import time

baseUrl = "https://www.goibibo.com/"
driver = webdriver.Firefox()
driver.maximize_window()
driver.get(baseUrl)
driver.implicitly_wait(10)
partialText = "Del"
textToSelect = "Delhi, India(DEL)"

textElement = driver.find_element(By.ID,  "react-autosuggest__input")
textElement.send_keys(partialText)


ulElement = driver.find_element(By.ID, "react-autosuggest__suggestions-list")
inner_html = ulElement.get_attribute("innerHTML")
print(inner_html)

driver.quit()


# Step 1: Click the 'From' container to reveal the actual input
from_container = WebDriverWait(driver, 10).until(
    EC.element_to_be_clickable((By.XPATH, "//span[text()='From']/following-sibling::p"))
)
from_container.click()

# Step 2: Find the input field (which is now visible) and type
from_input = driver.find_element(By.XPATH, "//input[@type='text']")
from_input.send_keys("Mumbai")

# Step 3: Wait for the dropdown and click the first city result
first_suggestion = WebDriverWait(driver, 10).until(
    EC.element_to_be_clickable((By.XPATH, "//ul[@id='autoSuggest-list']//li[1]"))
)
first_suggestion.click()