
import streamlit as st

from datetime import date

from src.expense_manager import add_expense
from src.data_manager import load_expenses


st.set_page_config(
    page_title="Personal Expense Tracker",
    page_icon="💰",
    layout="wide"
)

st.title("💰 Personal Expense Tracker")

st.write(
    "Manage your daily expenses and understand "
    "your spending habits."
)

st.sidebar.title("Navigation")

page = st.sidebar.selectbox(
    "Choose a page",
    ["Dashboard", "Add Expense", "View Expenses"]
)

# EXPENSE PAGE
if page == "Add Expense":

    st.header("Add New Expense")

    with st.form("expense_form"):

        expense_date = st.date_input(
            "Expense Date",
            value=date.today()
        )

        category = st.selectbox(
            "Category",
            [
                "Food",
                "Transport",
                "Education",
                "Shopping",
                "Entertainment",
                "Health",
                "Other"
            ]
        )

        amount = st.number_input(
            "Amount (NPR)",
            min_value=0.0,
            step=10.0
        )

        description = st.text_input(
            "Description"
        )

        submitted = st.form_submit_button(
            "Save Expense"
        )

        if submitted:

            if amount <= 0:
                st.error("Amount must be greater than zero.")

            elif not description.strip():
                st.error("Please enter a description.")

            else:
                add_expense(
                    expense_date,
                    category,
                    amount,
                    description
                )

                st.success("Expense added successfully!")

# VIEW EXPENSES PAGE
elif page == "View Expenses":

    st.header("All Expenses")

    df = load_expenses()

    if df.empty:
        st.info("No expenses recorded yet.")

    else:
        st.dataframe(
            df,
            use_container_width=True
        )

# DASHBOARD PAGE
elif page == "Dashboard":

    st.header("Expense Dashboard")

    df = load_expenses()

    if df.empty:
        st.info("Start by adding your first expense.")

    else:
        total = df["amount"].sum()

        st.metric(
            "Total Expenses",
            f"NPR {total:,.2f}"
        )

        st.dataframe(
            df,
            use_container_width=True
        )
