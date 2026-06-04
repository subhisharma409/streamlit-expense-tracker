class Expense:
    def __init__(self, amount, category, date, description):
        if amount <= 0:
            raise ValueError("Amount must be greater than 0")

        self.amount = float(amount)
        self.category = category
        self.date = date
        self.description = description

    def to_dict(self):
        return {
            "Amount": self.amount,
            "Category": self.category,
            "Date": self.date,
            "Description": self.description
        }

    def __str__(self):
        return (
            f"Expense("
            f"Amount={self.amount}, "
            f"Category='{self.category}', "
            f"Date='{self.date}', "
            f"Description='{self.description}')"
        )