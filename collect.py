from bs4 import BeautifulSoup
import os
import pandas as pd

data_folder = "data"

d = {'Brand': [], 'Model': [], 'Title': [], 'Price': [], 'Link': []}

for file in os.listdir(data_folder):
    file_path = os.path.join(data_folder, file)
    with open(file_path, "r", encoding="utf-8") as f:
        html_doc = f.read()
        soup = BeautifulSoup(html_doc, 'lxml')
        
        products = soup.find_all("div", {"data-component-type": "s-search-result"})
        for product in products:
            title_tag = product.find("h2")
            title = title_tag.get_text(strip=True) if title_tag else "N/A"

            # Extract brand and model from title
            parts = title.split()
            brand = parts[0] if len(parts) > 0 else "N/A"
            model = " ".join(parts[1:5]) if len(parts) > 1 else "N/A"  # first few words after brand
            
            price_tag = product.find("span", class_="a-price-whole")
            price = price_tag.get_text(strip=True).replace(',', '') if price_tag else "N/A"
            
            link_tag = product.find("a", class_="a-link-normal")
            link = "https://www.amazon.in" + link_tag['href'] if link_tag else "N/A"

            d['Brand'].append(brand)
            d['Model'].append(model)
            d['Title'].append(title)
            d['Price'].append(price)
            d['Link'].append(link)

# Save to CSV
df = pd.DataFrame(d)
df.to_csv("products_clean.csv", index=False, encoding='utf-8')

# Optional: print first 5 rows
print(df.head())
