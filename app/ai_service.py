from groq import Groq
from sqlalchemy.orm import Session
from app.models import Book, Sale
import os
import json
from collections import defaultdict


class AIService:
    def __init__(self):
        self.client = Groq(
            api_key=os.getenv("GROQ_API_KEY")
        )

  
    def call_ai(self, system_prompt: str, user_prompt: str):

        response = self.client.chat.completions.create(
            model="llama-3.1-8b-instant",  # Stable + widely available
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt}
            ],
            temperature=0.3,
            max_tokens=1000
        )

        return response.choices[0].message.content

    # -------------------------------------------------
    #  AI SALES SUMMARY
    # -------------------------------------------------
    def sales_summary(self, req, db: Session):

        sales = db.query(Sale).filter(
            Sale.sale_date >= req.start_date,
            Sale.sale_date <= req.end_date
        ).all()

        total_revenue = sum(s.sale_price * s.quantity_sold for s in sales)
        total_books_sold = sum(s.quantity_sold for s in sales)

        book_sales = defaultdict(int)
        category_revenue = defaultdict(float)
        monthly_revenue = defaultdict(float)

        for s in sales:
            book_sales[s.book.title] += s.quantity_sold
            category_revenue[s.book.category] += s.sale_price * s.quantity_sold
            month = s.sale_date.strftime("%Y-%m")
            monthly_revenue[month] += s.sale_price * s.quantity_sold

        top_books = sorted(
            book_sales,
            key=book_sales.get,
            reverse=True
        )[:5]

        system_prompt = """
You are a senior retail business analyst specializing in bookstore sales analytics.
Provide clear, data-driven, executive-level summaries.
"""

        user_prompt = f"""
Analyze the following bookstore sales data between {req.start_date} and {req.end_date}.

Sales Metrics:
- Total Revenue: {total_revenue}
- Total Books Sold: {total_books_sold}
- Top 5 Books: {top_books}
- Revenue by Category: {dict(category_revenue)}
- Monthly Revenue Breakdown: {dict(monthly_revenue)}

Provide:
1. A concise executive summary (5-7 lines)
2. Key trends observed
3. Best performing category and why
4. Underperforming segments
5. 3 actionable business recommendations
"""

        result = self.call_ai(system_prompt, user_prompt)
        return {"summary": result}

    # -------------------------------------------------
    # AI INVENTORY RISK PREDICTOR
    # -------------------------------------------------
    def inventory_risk(self, db: Session):

        books = db.query(Book).all()
        inventory_data = []

        for b in books:
            total_sold = sum(s.quantity_sold for s in b.sales)
            velocity = total_sold / 90 if total_sold else 0

            inventory_data.append({
                "book": b.title,
                "stock_quantity": b.stock_quantity,
                "sales_velocity_per_day": round(velocity, 2)
            })

        system_prompt = """
You are an AI inventory optimization expert.
Predict stock-out risks using sales velocity and stock levels.
"""

        user_prompt = f"""
Below is the inventory and recent sales velocity data:

{json.dumps(inventory_data, indent=2)}

For each book:
- Identify if it is at risk of stock-out
- Estimate days remaining before stock depletion
- Suggest reorder quantity
- Highlight critical priority items

Return output in structured bullet points.
"""

        result = self.call_ai(system_prompt, user_prompt)
        return {"inventory_risk": result}

    # -------------------------------------------------
    # AI SMART QUERY (NATURAL LANGUAGE)
    # -------------------------------------------------
   

    def smart_query(self, req, db: Session):
    
        total_books = db.query(Book).count()
        total_sales = db.query(Sale).count()

        total_revenue = sum(
            s.sale_price * s.quantity_sold
            for s in db.query(Sale).all()
        )

        system_prompt = "You are a bookstore AI assistant."

        user_prompt = f"""
        Store Summary:
        Total Books: {total_books}
        Total Sales: {total_sales}
        Total Revenue: {total_revenue}

        User Question:
        {req.question}

        Answer clearly and briefly.
        """

        return self.call_ai(system_prompt, user_prompt)