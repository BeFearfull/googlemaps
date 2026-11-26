from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver  = webdriver.Chrome()
driver.get("https://www.google.com/maps")
search = driver.find_element(By.ID, "ucc-1")
found = False
for char in "Howrah Station Road":
    search.send_keys(char)
    suggestions = driver.find_elements(By.XPATH, "//div[@role='grid']")
    for suggestion in suggestions:
        if "Howrah Station Road" in suggestion.text:
            print("Howrah Station Road is present in the suggestions.")
            suggestion.click()
            found = True
            break
    if found:
        break
    time.sleep(1)
time.sleep(10)  
if not found:
    print("Howrah Station Road is NOT present in the suggestions.")

driver.quit()