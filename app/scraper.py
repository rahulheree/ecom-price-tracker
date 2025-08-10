import time
import traceback
from playwright.sync_api import sync_playwright

def fetch_amazon_price(url: str) -> float | None:
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        page.goto(url)
        try:
            page.wait_for_selector('.a-price-whole', timeout=5000)
            price_text = page.text_content('.a-price-whole')
            if price_text:
                clean_price = price_text.replace(',', '').strip()
                return float(clean_price)
        except Exception as e:
            print(f"Amazon scrape error: {e}")
            traceback.print_exc()
        finally:
            browser.close()
    return None
