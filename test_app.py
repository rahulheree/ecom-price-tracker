import requests
import json
import time

# The base URL of your running FastAPI application
API_URL = "http://localhost:8000/api"

# --- 1. Create a New Product with the Provided Link ---
new_product_id = "hp_wireless_mouse_m290"
new_product_data = {
    "id": new_product_id,
    "product_name": "HP M290 Wireless Mouse",
    "url_amazon": "https://www.amazon.in/HP-M190-Wireless-Mouse-AB3C6AA/dp/B0DXNTYWHV/ref=sr_1_2_sspa?crid=M1S2Z5MK7GBT&dib=eyJ2IjoiMSJ9.0YGdsoD7tqjyEccAhhJA-NkzlJUS55IkTTdaMpyL2qrKbWICTUBAmYQhaKnhcKqqK6wXc2x3SH_r72JcvLxzFqaonV9hv6Dm0x1-PmQlzLpPcDInmNxGuJmAV5m0WtVx1E9tEcu6e0z0MHQxTBFkjILNQkS21ZOhS5jxmWaSR1sHhgodlRXyVD5o-XtRUWL4ai5jT75gnwj6mGRn9g-F6MJOjvqcIlYc9wgdxx40p2U.xWrGqS_LK5bcc5X5fW_v50g-wDbDf1yVEjsY9VtgV9A&dib_tag=se&keywords=mouse&qid=1754832708&sprefix=mouse%2Caps%2C386&sr=8-2-spons&sp_csd=d2lkZ2V0TmFtZT1zcF9hdGY&th=1"
}

print(" STEP 1: Creating a new product...")
try:
    # Send a POST request to create the new product
    response = requests.post(f"{API_URL}/products/", json=new_product_data)
    response.raise_for_status() 
    print("✅ Success! New product created:")
    print(json.dumps(response.json(), indent=2))

except requests.exceptions.RequestException as e:
    print(f"❌ Error creating product: {e}")
    exit()

# --- 2. Trigger the Scraping Process ---
print(f"\n STEP 2: Sending request to scrape product: {new_product_id}")
try:
    # Send a POST request to the scrape endpoint
    scrape_response = requests.post(f"{API_URL}/scrape/{new_product_id}")
    scrape_response.raise_for_status()
    print("✅ Scraping task started successfully in the background.")

except requests.exceptions.RequestException as e:
    print(f"❌ Error starting scraper: {e}")
    exit()

# Give the scraper time to work
print("\n...Waiting 15 seconds for the scraper to launch and find the price...")
time.sleep(15)

# --- 3. Fetch the Scraped Price ---
print(f"\n STEP 3: Fetching price history for product: {new_product_id}")
try:
    # Send a GET request to the prices endpoint
    prices_response = requests.get(f"{API_URL}/products/{new_product_id}/prices")
    prices_response.raise_for_status()

    scraped_data = prices_response.json()
    if not scraped_data:
        print("🟡 No price was found. This can happen if the website structure changed.")
        print("   Check the terminal running 'main.py' for any scraper errors.")
    else:
        print("✅ Success! Scraped prices retrieved:")
        print(json.dumps(scraped_data, indent=2))

except requests.exceptions.RequestException as e:
    print(f"❌ Error fetching prices: {e}")