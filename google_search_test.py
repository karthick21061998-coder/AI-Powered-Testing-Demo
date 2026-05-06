# Import required modules
from selenium import webdriver                      # Used to control the browser
from selenium.webdriver.common.by import By        # Helps locate elements on the page
from selenium.webdriver.common.keys import Keys    # Used to send keyboard inputs (like Enter)
import time                                        # Used to pause execution for a few seconds

# Step 1: Initialize the Chrome WebDriver
# Make sure you have ChromeDriver installed and added to your system PATH
driver = webdriver.Chrome()

# Step 2: Open Google homepage
driver.get("https://www.google.com")

# Step 3: Wait for the page to load (simple wait for beginners)
time.sleep(2)

# Step 4: Locate the search box using its name attribute
search_box = driver.find_element(By.NAME, "q")

# Step 5: Type the search query into the search box
search_box.send_keys("Top AI trends in Software Testing 2026")

# Step 6: Press Enter to perform the search
search_box.send_keys(Keys.RETURN)

# Step 7: Wait for search results to load
time.sleep(3)

# Step 8: Get the page title
page_title = driver.title

# Step 9: Verify if the title contains the word 'Google'
if "Google" in page_title:
    print("Test Passed: 'Google' found in the page title.")
else:
    print("Test Failed: 'Google' NOT found in the page title.")

# Step 10: Close the browser
driver.quit()
