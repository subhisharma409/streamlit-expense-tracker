import pandas as pd
import os

FILE_PATH = "data/expenses.csv"


def save_expense(expense):
    expense_data = expense.to_dict()

    if os.path.exists(FILE_PATH):

        try:
            df = pd.read_csv(FILE_PATH)

        except pd.errors.EmptyDataError:
            df = pd.DataFrame(
                columns=[
                    "Amount",
                    "Category",
                    "Date",
                    "Description"
                ]
            )

        new_row = pd.DataFrame([expense_data])

        df = pd.concat(
            [df, new_row],
            ignore_index=True
        )

    else:
        df = pd.DataFrame([expense_data])

    # Save DataFrame to CSV
    df.to_csv(FILE_PATH, index=False)


def load_expenses():

    if os.path.exists(FILE_PATH):

        try:
            return pd.read_csv(FILE_PATH)

        except pd.errors.EmptyDataError:
            return pd.DataFrame(
                columns=[
                    "Amount",
                    "Category",
                    "Date",
                    "Description"
                ]
            )

    return pd.DataFrame(
        columns=[
            "Amount",
            "Category",
            "Date",
            "Description"
        ]
    )