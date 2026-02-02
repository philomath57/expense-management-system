# Expense Management System
A Full-Stack Python Application using FastAPI, Streamlit, and MySQL

## 1. Introduction
The Expense Management System is a full-stack Python application designed to help users record, manage, analyze, and visualize personal expenses efficiently. The system integrates a FastAPI backend, a Streamlit frontend, and a MySQL database to provide a complete expense tracking and analytics solution.

## 2. System Architecture
The system follows a three-tier architecture:
- Frontend (Streamlit)
- Backend (FastAPI)
- Database (MySQL)

## 3. Features
- Add and update daily expenses
- Category-wise analytics for selected date ranges
- Monthly expense breakdown
- Interactive tables and charts (bar chart and line chart)

## 4. Technology Stack
Backend: FastAPI, Pydantic, Uvicorn  
Frontend: Streamlit  
Database: MySQL  
Libraries: Pandas, Requests, mysql-connector-python

## 5. Project Structure
Expense_Management/
- backend/
  - server.py
  - db_helper.py
- frontend/
  - app.py
- requirements.txt
- README.md

## 6. Database Schema
Table: expenses
- id (INT, Primary Key)
- expense_date (DATE)
- amount (FLOAT)
- category (VARCHAR)
- notes (TEXT)

## 7. API Endpoints
GET /expenses/{expense_date}  
POST /expenses/{expense_date}  
POST /analytics/  
GET /monthly_breakdown/

## 8. Installation and Setup
1. Install dependencies:
   pip install -r requirements.txt
2. Configure database credentials in db_helper.py
3. Run backend:
   uvicorn server:app --reload
4. Run frontend:
   streamlit run app.py

## 9. Learning Outcomes
- REST API development using FastAPI
- SQL aggregation and analytics
- Data visualization with Streamlit
- Full-stack Python application design

## 10. Future Enhancements
- User authentication
- Budget alerts
- Export reports
- Cloud deployment

## 11. Author
Expense Management System Project
