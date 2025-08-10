import time
import uuid 
from sqlmodel import SQLModel, Field, Relationship
from typing import List, Optional

class Product(SQLModel, table=True):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()), primary_key=True)
    product_name: str = Field(index=True, unique=True)
    url_amazon: Optional[str] = None
    url_flipkart: Optional[str] = None

    prices: List["PriceHistory"] = Relationship(back_populates="product", sa_relationship_kwargs={"lazy": "select"})

class PriceHistory(SQLModel, table=True):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()), primary_key=True)
    product_id: str = Field(foreign_key="product.id")
    site_name: str
    price: float
    timestamp: int = Field(default_factory=lambda: int(time.time()))
    
    product: "Product" = Relationship(back_populates="prices")