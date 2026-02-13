from sqlalchemy import Column, Integer, String, Float, Date, ForeignKey
from sqlalchemy.orm import relationship
from .database import Base

class Book(Base):
    __tablename__ = "books"
    id = Column(Integer, primary_key=True)
    title = Column(String)
    author = Column(String)
    category = Column(String)
    price = Column(Float)
    stock_quantity = Column(Integer)
    published_year = Column(Integer)
    sales = relationship("Sale", back_populates="book")

class Sale(Base):
    __tablename__ = "sales"
    id = Column(Integer, primary_key=True)
    book_id = Column(Integer, ForeignKey("books.id"))
    quantity_sold = Column(Integer)
    sale_price = Column(Float)
    sale_date = Column(Date)
    payment_mode = Column(String)
    book = relationship("Book", back_populates="sales")
