import streamlit as st

from models.expense import Expense
from utils.file_handler import (
    save_expense,
    load_expenses
)

st.set_page_config(
    page_title="Expense Tracker",
    page_icon="💰",
    layout="wide"
)

st.title("💰 Expense Tracker")

with st.form("expense_form"):

    amount = st.number_input(
        "Amount",
        min_value=0.0,
        step=1.0
    )

    category = st.selectbox(
        "Category",
        [
            "Food",
            "Travel",
            "Shopping",
            "Bills",
            "Entertainment",
            "Other"
        ]
    )

    date = st.date_input("Date")

    description = st.text_input(
        "Description"
    )

    submitted = st.form_submit_button(
        "Add Expense"
    )

if submitted:

    try:
        expense = Expense(
            amount,
            category,
            date,
            description
        )

        save_expense(expense)

        st.success(
            "Expense added successfully!"
        )

    except Exception as e:
        st.error(f"Error: {e}")

st.subheader("Recent Expenses")

df = load_expenses()

st.dataframe(
    df,
    use_container_width=True
)