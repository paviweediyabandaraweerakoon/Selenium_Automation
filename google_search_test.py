from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time

# Step 1: Launch browser
driver = webdriver.Chrome()  # Ensure ChromeDriver is installed
driver.maximize_window()

# Step 2: Open Google
driver.get("https://www.google.com")
time.sleep(2)

# Step 3: Locate search box and enter query
search_box = driver.find_element(By.NAME, "q")
search_box.send_keys("Selenium WebDriver")
search_box.send_keys(Keys.RETURN)  # Press Enter

# Step 4: Wait for results
time.sleep(3)

# Step 5: Verify search worked
if "Selenium WebDriver" in driver.title:
    print("✅ Test Passed: Google search works!")
else:
    print("❌ Test Failed: Search not successful!")

# Step 6: Close browser
driver.quit()
