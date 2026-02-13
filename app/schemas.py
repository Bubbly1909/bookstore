from pydantic import BaseModel
from datetime import date
from typing import Optional

class BookBase(BaseModel):
    title: str; author: str; category: str
    price: float; stock_quantity: int; published_year: int

class BookCreate(BookBase): pass
class BookUpdate(BaseModel):
    title: Optional[str]; author: Optional[str]; category: Optional[str]
    price: Optional[float]; stock_quantity: Optional[int]; published_year: Optional[int]

class SaleBase(BaseModel):
    book_id: int; quantity_sold: int; sale_price: float
    sale_date: date; payment_mode: str
class SaleCreate(SaleBase): pass

class AISalesSummaryRequest(BaseModel):
    start_date: date; end_date: date
class AIAskRequest(BaseModel):
    question: str
