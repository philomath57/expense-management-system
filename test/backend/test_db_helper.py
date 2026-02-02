from backend import db_helper

def test_fetch_expense_for_date():
    expense_details = db_helper.fetch_expense_for_date("2024-08-15")

    assert len(expense_details) == 1
    assert expense_details[0]["amount"] == 10.0
    assert expense_details[0]["category"] == "Shopping"


def test_fetch_expense_summary():
    summary = db_helper.fetch_expense_summary("2099-08-12", "2089-08-12")
    assert len(summary) == 0
