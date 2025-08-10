import traceback
from fastapi import APIRouter, Depends, HTTPException, BackgroundTasks
from sqlmodel import Session
from ..database import get_session, engine 
from ..models import Product, PriceHistory
from ..crud import get_product, create_product, add_price_history, get_price_history
from ..scraper import fetch_amazon_price

router = APIRouter()

@router.post("/products/", response_model=Product)
def create_new_product(product: Product, session: Session = Depends(get_session)):
    traceback.print_exc()
    return create_product(session, product)

@router.get("/products/{product_id}/prices")
def read_price_history(product_id: str, session: Session = Depends(get_session)):
    product = get_product(session, product_id)
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    prices = get_price_history(session, product_id)
    traceback.print_exc()
    return prices

@router.post("/scrape/{product_id}")
def scrape_product_price(
    product_id: str,
    background_tasks: BackgroundTasks,
    session: Session = Depends(get_session)
):
    product = get_product(session, product_id)
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")

    def scrape_and_store():
        prices = []
        if product.url_amazon:
            price = fetch_amazon_price(product.url_amazon)
            if price:
                prices.append(("amazon", price))

        # TODO:flipkart 
        # TODO: add price drop alert

        with Session(engine) as task_session:
            for site, price in prices:
                price_record = PriceHistory(
                    product_id=product.id,
                    site_name=site,
                    price=price
                )
                add_price_history(task_session, price_record)
        

    background_tasks.add_task(scrape_and_store)
    traceback.print_exc()
    return {"message": "Scraping started in background"}