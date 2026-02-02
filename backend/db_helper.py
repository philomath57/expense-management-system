import mysql.connector
from contextlib import contextmanager

@contextmanager
def get_db_cursor(commit = False):
    connection = mysql.connector.connect(
        host = "localhost",
        user = "root",
        password = "Iampaul57@",
        database = "expense_manager"
    )

    cursor = connection.cursor(dictionary = True)
    yield cursor
    if commit:
        connection.commit()

    cursor.close()
    connection.close()


def fetch_expense_for_date(expense_date):

    with get_db_cursor() as cursor:
        cursor.execute("Select * from expenses where expense_date = %s", (expense_date,))
        expense = cursor.fetchall()
        return expense
    

def insert_expense(expense_date, amount, category, notes):
    
    with get_db_cursor(commit=True) as cursor:
        cursor.execute(
            "Insert into expenses (expense_date, amount, category, notes) values (%s, %s, %s, %s)", 
            (expense_date, amount, category, notes)
            )
        

def delete_expense_for_date(expense_date):

    with get_db_cursor(commit=True) as cursor:
        cursor.execute(
            "Delete from expenses where expense_date = %s",
            (expense_date,)
        )

def fetch_expense_summary(start_date, end_date):

    with get_db_cursor() as cursor:
        cursor.execute(
            "Select category, sum(amount) as total from expenses where expense_date Between %s and %s group by category",
            (start_date, end_date)
        )
        summary_data = cursor.fetchall()
        return summary_data
    
def fetch_data_monthly():
    with get_db_cursor() as cursor:
        cursor.execute("""
                        SELECT
                            DATE_FORMAT(month_start, '%M %Y') AS month_name,
                            total_expense
                        FROM (
                            SELECT
                                DATE_FORMAT(expense_date, '%Y-%m-01') AS month_start,
                                SUM(amount) AS total_expense
                            FROM expenses
                            GROUP BY DATE_FORMAT(expense_date, '%Y-%m-01')
                        ) t
                        ORDER BY month_start;
                        """)
        monthly_data = cursor.fetchall()
        return monthly_data
    

if __name__ == "__main__":
    # expenses = fetch_expense_for_date("2024-09-30")
    # print(expenses)
    # insert_expense("2025-09-02", 200, "Bills", "Electricity Bills")
    # delete_expense_for_date("2025-09-02")
    # expenses = fetch_expense_for_date("2025-09-02")
    # summary = fetch_expense_summary("2024-08-01", "2024-08-05")
    # monthly_breakdown = fetch_data_monthly()
    # print(monthly_breakdown)
    pass

