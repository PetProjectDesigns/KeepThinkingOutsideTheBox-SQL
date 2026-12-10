# Import selenium
from selenium import webdriver

# Set up the WebDriver No path needed! Selenium finds the driver automatically.
driver = webdriver.Chrome()

# Navigate to a website
driver.get("https://www.google.com")

# Interact with the web page
from selenium.webdriver.common.by import By
search_box = driver.find_element(By.NAME, "q")

search_box.send_keys("Python")
search_box.submit()

# Close the browser
driver.quit()