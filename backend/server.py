from fastapi import FastAPI, HTTPException
from datetime import date
import db_helper
from typing import List
from pydantic import BaseModel

app = FastAPI()

class Expenses(BaseModel):
    # expense_date: date
    amount: float
    category: str
    notes: str

class Date_Range(BaseModel):
    start_date: date
    end_date: date




@app.get("/expenses/{expense_date}", response_model = List[Expenses])
def get_expenses(expense_date: date):
    expenses = db_helper.fetch_expense_for_date(expense_date)

    if expenses is None:
        raise HTTPException(status_code=500, detail="Failed to retrieve data from the database")
    return expenses

@app.post("/expenses/{expense_date}")
def add_or_update_records(expense_date: date, expenses: List[Expenses]):
    db_helper.delete_expense_for_date(expense_date)
    for expense in expenses:
        db_helper.insert_expense(expense_date, expense.amount, expense.category, expense.notes)
    return (f"Records Updated Successfully")


@app.post("/analytics/")
def get_analytics(date_range: Date_Range):
    data = db_helper.fetch_expense_summary(date_range.start_date, date_range.end_date)
    if data is None:
        raise HTTPException(status_code=500, detail="Failed to retrieve data from the database")
    
    total = sum([row["total"] for row in data])
    breakdown = {}
    for row in data:
        percentage = (row["total"]/total)*100 if total != 0 else 0
        breakdown[row["category"]] = {
            "total": row["total"],
            "percentage": percentage
        }
    
    return breakdown


@app.get("/monthly_breakdown")
def get_monthly_breakdown():
    monthly_data = db_helper.fetch_data_monthly()

    if monthly_data is None:
        raise HTTPException(status_code=500, detail="Failed to retrieve data from the database")
    return monthly_data 