#  AI-Powered Book Store Backend

A FastAPI-based backend service for managing a Book Store system with AI-powered business insights using Groq (LLaMA3).

This project demonstrates backend development, database design, analytics generation, and LLM integration.

---

#  Features

##  Core Features
- Book CRUD operations
- Sales transaction recording
- Revenue tracking
- Stock management
- Date-based filtering
- Pagination & category filtering

##  Analytics
- Top-selling books
- Revenue by category
- Low-stock detection
- Sales performance metrics

##  AI Capabilities
- AI-generated sales summaries
- Inventory risk analysis
- Smart business Q&A endpoint
- Strategic business recommendations

---

#  Tech Stack

- Backend: FastAPI
- Database: SQLite / PostgreSQL
- ORM: SQLAlchemy
- AI Model: Groq (llama3-8b-8192)
- Validation: Pydantic
- Server: Uvicorn
- Environment Config: python-dotenv


# Setup Instructions

##  Create Virtual Environment

python -m venv env

Activate:

Windows:
env\Scripts\activate

---

## Install Dependencies

pip install -r requirements.txt
---

##  Configure Environment Variables

Create a .env file:

GROQ_API_KEY=your_groq_api_key_here

---

##  Run Application

uvicorn app.main:app --reload

Open Swagger UI:

http://127.0.0.1:8000/docs

---

# API Endpoints

## Books

POST /books
GET /books

Supports:
- Pagination
- Category filter

---

## Sales

POST /sales
GET /sales?start_date=YYYY-MM-DD&end_date=YYYY-MM-DD

---

## Analytics

GET /analytics/top-books
GET /analytics/revenue-by-category
GET /analytics/low-stock

---

## AI Endpoints

###  AI Sales Summary

POST /ai/sales-summary

Body:
{
  "start_date": "2024-01-01",
  "end_date": "2024-12-31"
}

---

###  AI Inventory Risk

GET /ai/inventory-risk

---

###  Smart Business Query

POST /ai/ask

Body:
{
  "question": "Which category generated the highest revenue?"
}

Example Questions:
- Is the store financially healthy?
- What strategy should we use to increase revenue?
---

#  Seed Dummy Data

Run:

python app/seed.py

This will insert sample books and sales data.

---

#  Error Handling

- Input validation via Pydantic
- Graceful API error responses
- API key validation
- Token overflow prevention
- Date validation

---

Backend + AI Integration Project using FastAPI and Groq.
