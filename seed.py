# from app.database import Base, engine, SessionLocal
# from app.models import Book, Sale
# from datetime import date
# import random

# Base.metadata.create_all(bind=engine)
# db = SessionLocal()
# categories = ["Fiction","Tech","Business","Kids"]

# books = []
# for i in range(1,31):
#     b = Book(title=f"Book{i}", author=f"Author{i}", category=random.choice(categories),
#              price=random.randint(100,500), stock_quantity=random.randint(5,50), published_year=2020+i%5)
#     db.add(b); books.append(b)
# db.commit()

# for _ in range(200):
#     book = random.choice(books)
#     sale_date = date(2026, random.randint(1,3), random.randint(1,28))
#     s = Sale(book_id=book.id, quantity_sold=random.randint(1,5),
#              sale_price=book.price, sale_date=sale_date,
#              payment_mode=random.choice(["UPI","Card","Cash"]))
#     db.add(s)
# db.commit(); db.close()
# print("Dummy data seeded.")
from app.database import Base, engine, SessionLocal
from app.models import Book, Sale
from datetime import date
import random

# Create tables if not exist
Base.metadata.create_all(bind=engine)
db = SessionLocal()

# ----- Specific book data -----
books_data = [
    {"title": "Book Title 5", "author": "Olivia Wilson", "category": "Technology", "price": 738.45, "stock_quantity": 38, "published_year": 2021},
    {"title": "Book Title 6", "author": "Olivia Wilson", "category": "Self-Help", "price": 636.39, "stock_quantity": 42, "published_year": 2021},
    {"title": "Book Title 7", "author": "John Smith", "category": "Fiction", "price": 924.5, "stock_quantity": 83, "published_year": 2019},
    {"title": "Book Title 8", "author": "Raj Mehta", "category": "Kids", "price": 338.11, "stock_quantity": 73, "published_year": 2021},
    {"title": "Book Title 9", "author": "Priya Sharma", "category": "Fiction", "price": 548.06, "stock_quantity": 89, "published_year": 2022},
    {"title": "Book Title 10", "author": "Raj Mehta", "category": "History", "price": 712.97, "stock_quantity": 69, "published_year": 2018},
    {"title": "Book Title 11", "author": "Olivia Wilson", "category": "Fiction", "price": 519.25, "stock_quantity": 57, "published_year": 2021},
    {"title": "Book Title 12", "author": "Olivia Wilson", "category": "Business", "price": 1000.94, "stock_quantity": 60, "published_year": 2019},
    {"title": "Book Title 13", "author": "David Lee", "category": "Business", "price": 691.49, "stock_quantity": 8, "published_year": 2023},
    {"title": "Book Title 14", "author": "Anita Rao", "category": "Technology", "price": 602.27, "stock_quantity": 64, "published_year": 2020},
    {"title": "Book Title 15", "author": "Sophia Brown", "category": "Self-Help", "price": 480.85, "stock_quantity": 22, "published_year": 2019},
    {"title": "Book Title 16", "author": "Anita Rao", "category": "Kids", "price": 826.03, "stock_quantity": 76, "published_year": 2019},
    {"title": "Book Title 17", "author": "David Lee", "category": "History", "price": 1102.35, "stock_quantity": 44, "published_year": 2017},
    {"title": "Book Title 18", "author": "Priya Sharma", "category": "Self-Help", "price": 925.69, "stock_quantity": 20, "published_year": 2015},
    {"title": "Book Title 19", "author": "Emily Carter", "category": "Business", "price": 862.9, "stock_quantity": 38, "published_year": 2018},
    {"title": "Book Title 20", "author": "Daniel Clark", "category": "Self-Help", "price": 856.18, "stock_quantity": 17, "published_year": 2016},
    {"title": "Book Title 21", "author": "John Smith", "category": "Technology", "price": 1083.86, "stock_quantity": 87, "published_year": 2024},
    {"title": "Book Title 22", "author": "Emily Carter", "category": "Business", "price": 819, "stock_quantity": 49, "published_year": 2015},
    {"title": "Book Title 23", "author": "Daniel Clark", "category": "Self-Help", "price": 879.76, "stock_quantity": 38, "published_year": 2022},
    {"title": "Book Title 24", "author": "Michael Johnson", "category": "Kids", "price": 220.8, "stock_quantity": 52, "published_year": 2019},
    {"title": "Book Title 25", "author": "Olivia Wilson", "category": "Technology", "price": 1049.19, "stock_quantity": 46, "published_year": 2022},
    {"title": "Book Title 26", "author": "Daniel Clark", "category": "Technology", "price": 1166.33, "stock_quantity": 60, "published_year": 2024},
    {"title": "Book Title 27", "author": "Daniel Clark", "category": "Business", "price": 302.8, "stock_quantity": 55, "published_year": 2023},
    {"title": "Book Title 28", "author": "Daniel Clark", "category": "Business", "price": 473.62, "stock_quantity": 33, "published_year": 2021},
    {"title": "Book Title 29", "author": "John Smith", "category": "Technology", "price": 221.68, "stock_quantity": 24, "published_year": 2016},
    {"title": "Book Title 30", "author": "Emily Carter", "category": "Fiction", "price": 465.58, "stock_quantity": 7, "published_year": 2020}
]

# Insert books into DB
books = []
for b_data in books_data:
    book = Book(**b_data)
    db.add(book)
    books.append(book)

db.commit()


for _ in range(200):
    book = random.choice(books)
    sale_date = date(2026, random.randint(1,3), random.randint(1,28))
    sale = Sale(
        book_id=book.id,
        quantity_sold=random.randint(1,5),
        sale_price=book.price,
        sale_date=sale_date,
        payment_mode=random.choice(["UPI","Card","Cash"])
    )
    db.add(sale)

db.commit()
db.close()
print("Books and sales inserted successfully!")
