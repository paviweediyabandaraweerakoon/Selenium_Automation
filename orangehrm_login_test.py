from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

# Step 1: Launch browser
driver = webdriver.Chrome()  # or Edge if needed
driver.maximize_window()

# Step 2: Open OrangeHRM login page
driver.get("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")

# Step 3: Wait until username field is visible
wait = WebDriverWait(driver, 10)  # waits up to 10 seconds
username_field = wait.until(EC.presence_of_element_located((By.NAME, "username")))
password_field = wait.until(EC.presence_of_element_located((By.NAME, "password")))

# Step 4: Enter credentials
username_field.send_keys("Admin")
password_field.send_keys("admin123")

# Step 5: Click login button
login_button = wait.until(EC.element_to_be_clickable((By.XPATH, "//button[@type='submit']")))
login_button.click()

# Step 6: Verify login success
try:
    dashboard = wait.until(EC.presence_of_element_located((By.XPATH, "//h6[text()='Dashboard']")))
    print("✅ Login Successful - Dashboard loaded!")
except:
    print("❌ Login Failed!")

time.sleep(3)
driver.quit()
