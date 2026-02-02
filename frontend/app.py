import streamlit as st
from datetime import datetime
import requests
import pandas as pd

API_URL = "http://localhost:8000"

st.title("Expense Management System")

tab1, tab2, tab3 = st.tabs(["Add/Update", "Analytics", "Monthly Breakdown"])


with tab1:
    input_date = st.date_input("Enter Date: ", datetime(2024,8,1))
    response = requests.get(f"{API_URL}/expenses/{input_date}")
    if response.status_code == 200:
        retrieved_data = response.json()
        # st.write(retrieved_data)
    else:
        st.error("Failed to retrieve Data")
        retrieved_data = []

    categories = ["Food", "Shopping", "Entertainment", "Other", "Rent"]


    with st.form(key="expense_form"):
        expenses = []

        for i in range(5):

            if i < len(retrieved_data):
                amount = retrieved_data[i]["amount"]
                category = retrieved_data[i]["category"]
                note = retrieved_data[i]["notes"]

            else:
                amount = 0.0
                category ="Shopping"
                note = ''

            col1, col2, col3 = st.columns(3)

            with col1:
                amount_input = st.number_input(label="Amount", min_value=0.0, value=amount, step=1.0, key=f"amount_{i}")

            with col2:
                category_input = st.selectbox(label="Category", options=categories, index=categories.index(category), key = f"category_{i}")

            with col3:
                note_input = st.text_input(label="Note", key = f"note_{i}", value = note)

            expenses.append({
                "amount": amount,
                "category": category,
                "notes": note
            })

        submit_button = st.form_submit_button()
        if submit_button:
            filtered_expenses = [expense for expense in expenses if expense["amount"] >= 0]

            response = requests.post(f"{API_URL}/expenses/{input_date}", json = filtered_expenses)

            if response.status_code == 200:
                st.write("Data Updated Successfully")
            else:
                st.write("Update Failed")


with tab2:
    col1, col2 = st.columns(2)

    with col1:
        start_date = st.date_input("Start Date", datetime(2024, 8, 1))
    
    with col2:
        end_date = st.date_input("Start Date", datetime(2024, 8, 5))

    if st.button("Get Analytics"):
        payload = {
            "start_date": start_date.strftime("%Y-%m-%d"),
            "end_date": end_date.strftime("%Y-%m-%d")
        }
        
        response = requests.post(f"{API_URL}/analytics/", json=payload)
        if response.status_code != 200:
            st.error(f"API error {response.status_code}")
            st.text(response.text)
            st.stop()
        response = response.json()

        data = {
            "Category": list(response.keys()),
            "Total": [response[category]["total"] for category in response],
            "Percentage": [response[category]["percentage"] for category in response]
        }

        df = pd.DataFrame(data)
        df_sorted = df.sort_values(by="Percentage", ascending=False)

        st.title("Expense Breakdown by Category")
        st.bar_chart(data=df_sorted.set_index("Category")["Percentage"])

        st.table(df_sorted)

with tab3:
    get_data = st.button(label="Get Monthly Expense Breakdown")
    if get_data:
        response = requests.get(f"{API_URL}/monthly_breakdown")
        if response.status_code == 200:
            response_data = response.json()
        else:
            print("Failed to Retrieve Data from the Database")
        
        data = {
            "Month Name": [row['month_name'] for row in response_data],
            "Total Expense": [expense["total_expense"]   for expense in response_data]

        }

        df = pd.DataFrame(data)
        # Convert Month string to datetime
        df["Month Name"] = pd.to_datetime(df["Month Name"], format="%B %Y")

        # Sort chronologically
        df = df.sort_values("Month Name")
        st.title("Monthly Expense Breakdown")
        st.line_chart(df.set_index('Month Name')["Total Expense"])


        st.table(df)
