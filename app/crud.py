from sqlmodel import Session, select
from .models import Product, PriceHistory

def get_product(session: Session, product_id: int) -> Product | None:
    return session.get(Product, product_id)

def create_product(session: Session, product: Product) -> Product:
    session.add(product)
    session.commit()
    session.refresh(product)
    return product

def add_price_history(session: Session, price_history: PriceHistory) -> PriceHistory:
    session.add(price_history)
    session.commit()
    session.refresh(price_history)
    return price_history

def get_price_history(session: Session, product_id: int):
    statement = select(PriceHistory).where(PriceHistory.product_id == product_id)
    return session.exec(statement).all()
