from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
import time
import pandas as pd

data = []

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
driver.get("https://coinmarketcap.com")

time.sleep(5)

rows = driver.find_elements(By.XPATH, "//tbody/tr")

print(len(rows))

for i in range(10):
    print("Row", i)
    print(rows[i].text)
    print("-" * 50)

first_row = rows[1]

columns = first_row.find_elements(By.TAG_NAME, "td")

print(columns[2].text)

for i, col in enumerate(columns):
    print(i, ":", col.text)

    coin_name = columns[2].text
price = columns[3].text
change_24h = columns[4].text
market_cap = columns[7].text

print("Coin:", coin_name)
print("Price:", price)
print("24h Change:", change_24h)
print("Market Cap:", market_cap)

for row in rows[1:11]:
    columns = row.find_elements(By.TAG_NAME, "td")

    coin_name = columns[2].text
    coin_name = columns[2].text.split("\n")[0]
    price = columns[3].text
    price = price.split("\n")[0]
    change_24h = columns[4].text
    market_cap = columns[7].text

    data.append({
    "Coin": coin_name,
    "Price": price,
    "24h Change": change_24h,
    "Market Cap": market_cap
})
    df = pd.DataFrame(data)

    df.to_csv("crypto_data.csv", index=False)

    print("CSV file created successfully!")

    print("Coin:", coin_name)
    print("Price:", price)
    print("24h Change:", change_24h)
    print("Market Cap:", market_cap)
    print("-" * 50)