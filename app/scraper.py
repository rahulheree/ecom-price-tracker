import traceback
from playwright.sync_api import sync_playwright

def fetch_amazon_price(url: str) -> float | None:
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        page.goto(url)
        try:
            price_text = page.text_content('#priceblock_ourprice')
            if price_text:
                return float(price_text.replace('₹', '').replace(',', '').strip())
        except Exception as e:
            print(f"Amazon scrape error: {e}")
        finally:
            browser.close()
        traceback.print_exc()
    return None
