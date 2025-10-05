from selenium import webdriver
from selenium.webdriver.common.by import By
import time
import os
import sys

sys.stdout.reconfigure(encoding='utf-8')

# Create data directory if it doesn't exist
if not os.path.exists("data"):
    os.makedirs("data")

driver = webdriver.Chrome()
query = "laptop"
file_index = 0

for i in range(1, 20):  
    driver.get(f"https://www.amazon.in/s?k={query}&page={i}&crid=3DSJ54HKEZHUW&sprefix=laptop%2Caps%2C212&ref=nb_sb_noss_2")
    time.sleep(5)  # wait for page to load
    
    products = driver.find_elements(By.CLASS_NAME, "s-result-item")
    print(f"{len(products)} items found on page {i} for '{query}'")
    
    page_html = ""
    for product in products:
        try:
            title = product.find_element(By.TAG_NAME, "h2").text
            price = product.find_element(By.CLASS_NAME, "a-price-whole").text
            print(f"Product: {title} | Price: ₹{price}")
        except:
            # Skip items without proper info
            continue
        
        # Save HTML for each product
        page_html += product.get_attribute("outerHTML") + "\n"

    # Save page HTML to a file
    with open(f"data/{query}_{file_index}.html", "w", encoding="utf-8") as f:
        f.write(page_html)
    file_index += 1

driver.quit()
