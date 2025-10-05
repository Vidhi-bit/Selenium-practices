from selenium import webdriver
from selenium.webdriver.common.by import By
import time
import sys

sys.stdout.reconfigure(encoding='utf-8')

driver = webdriver.Chrome()
query = "laptop"
for i in range(1, 20):  
    driver.get(f"https://www.amazon.in/s?k={query}&page={i}&crid=3DSJ54HKEZHUW&sprefix=laptop%2Caps%2C212&ref=nb_sb_noss_2")

    time.sleep(5)  # wait for page to load
    products = driver.find_elements(By.CLASS_NAME, "s-result-item")
    print (f"{len(products)} items found for '{query}'")
    for product in products:
        try:
            title = product.find_element(By.TAG_NAME, "h2").text
            price = product.find_element(By.CLASS_NAME, "a-price-whole").text
            print(f"Product: {title} | Price: ₹{price}")
        except:
            continue

driver.quit()
