

import asyncio
from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from datetime import date, datetime   
from app.database import Base, engine, get_db
from app.models import Book, Sale
from app.schemas import *
from app.ai_service import AIService
from dotenv import load_dotenv
load_dotenv()



Base.metadata.create_all(bind=engine)
app = FastAPI()
ai_service = AIService()

# ---- BOOK CRUD ----
@app.post("/books", response_model=BookBase)
def create_book(book: BookCreate, db: Session = Depends(get_db)):
    db_book = Book(**book.dict())
    db.add(db_book)
    db.commit()
    db.refresh(db_book)
    return db_book



@app.get("/books")
def list_books(
    skip: int = 0,              
    limit: int = 10,            
    category: str = None,        
    db: Session = Depends(get_db)
):
    query = db.query(Book)
    
    if category:  
        query = query.filter(Book.category == category)
    
    
    books = query.offset(skip).limit(limit).all()
    
    return books

# ---- SALES ----
@app.post("/sales", response_model=SaleBase)
def record_sale(sale: SaleCreate, db:Session=Depends(get_db)):
    db_sale = Sale(**sale.dict())
    db.add(db_sale)
    db.commit()
    db.refresh(db_sale)
    return db_sale

# @app.get("/sales")
# def sales_by_date(start_date:date, end_date:date, db:Session=Depends(get_db)):
#     return db.query(Sale).filter(Sale.sale_date>=start_date, Sale.sale_date<=end_date).all()

@app.get("/sales")
def get_sales(start_date: str, end_date: str, db: Session = Depends(get_db)):
    start = datetime.strptime(start_date, "%d-%m-%Y").date()
    end = datetime.strptime(end_date, "%d-%m-%Y").date()
    
    sales = db.query(Sale).filter(
        Sale.sale_date.between(start, end)
    ).all()
    
    return sales

# ---- ANALYTICS ----
@app.get("/analytics/top-books")
def top_books(db:Session=Depends(get_db)):
    data = [(b.title, sum(s.quantity_sold for s in b.sales)) for b in db.query(Book).all()]
    return sorted(data, key=lambda x:x[1], reverse=True)[:5]

@app.get("/analytics/revenue-by-category")
def revenue_by_category(db:Session=Depends(get_db)):
    result = {}
    for b in db.query(Book).all():
        result[b.category] = result.get(b.category,0) + sum(s.sale_price*s.quantity_sold for s in b.sales)
    return result

@app.get("/analytics/low-stock")
def low_stock(db:Session=Depends(get_db)):
    return [b for b in db.query(Book).all() if b.stock_quantity<10]

# ---- AI ENDPOINTS (async-safe) ----

# @app.post("/ai/sales-summary")
# async def ai_sales_summary(req: AISalesSummaryRequest, db: Session = Depends(get_db)):
#     loop = asyncio.get_event_loop()
#     return await loop.run_in_executor(None, lambda: ai_service.sales_summary_endpoint(req, db))

# @app.get("/ai/inventory-risk")
# async def ai_inventory_risk(db: Session = Depends(get_db)):
#     loop = asyncio.get_event_loop()
#     return await loop.run_in_executor(None, lambda: ai_service.inventory_risk_endpoint(db))

# @app.post("/ai/ask")
# async def ai_smart_query(req: AIAskRequest, db: Session = Depends(get_db)):
#     loop = asyncio.get_event_loop()
#     return await loop.run_in_executor(None, lambda: ai_service.smart_query_endpoint(req, db))
@app.post("/ai/sales-summary")
def ai_sales_summary(req: AISalesSummaryRequest, db: Session = Depends(get_db)):
    return ai_service.sales_summary(req, db)


@app.get("/ai/inventory-risk")
def ai_inventory_risk(db: Session = Depends(get_db)):
    return ai_service.inventory_risk(db)


@app.post("/ai/ask")
def ai_smart_query(req: AIAskRequest, db: Session = Depends(get_db)):
    return ai_service.smart_query(req, db)