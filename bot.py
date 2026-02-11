from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
driver.get("https://google.com")
print("Browser Opened Successfully")
time.sleep(10)

from selenium.webdriver.common.by import By

# ... your existing setup code (driver, options, etc.) ...

driver.get("https://scrapethissite.com/pages/simple/")

# Find ALL country name elements
countries = driver.find_elements(By.CLASS_NAME, "country-name")

# Loop through each element and print its text
for country in countries:
    print(country.text)

