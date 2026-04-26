from selenium import webdriver
from selenium.webdriver.common.by import By
import os

driver = webdriver.Firefox()
driver.implicitly_wait(6)
driver.maximize_window()
driver.get("https://www.plupload.com/examples")

# Target the hidden file input element, not the 'browse' button
file_input = driver.find_element(By.CSS_SELECTOR, "input[type='file']")

# Use an absolute path (added leading slash for Unix-based or use full Windows path)
file_path = os.path.abspath("/Users/Will/Documents/PycharmProjects/LetscodeIt/advanced/test.png")

file_input.send_keys(file_path)

file_upload = driver.find_element(By.ID, "uploader_start")

file_upload.click()

