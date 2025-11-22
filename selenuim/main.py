from selenium import webdriver
import time

driver = webdriver.Firefox()
# driver = webdriver.Chrome()

print("hi")
driver.get("https://www.google.com")
print("hi")
time.sleep(10)

driver.quit()
