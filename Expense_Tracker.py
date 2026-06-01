
import pyodbc



conn = pyodbc.connect(
    "DRIVER={SQL Server};"
    "SERVER=localhost;"
    "DATABASE=Money_Tracker;"
    "Trusted_Connection=yes;"
)

cursor = conn.cursor()
# expenses = []
accepted_categories = ["needs","wants","savings"]
while True:
    #Item
    Item = input("Expense: ")
    if Item.lower() == "end":
        break
    #Amount
    while True:
        try:
            Amount = float(input("Amount : "))
            break
        except ValueError:
            print("Invalid Input")
    #Category
    while True:
        Category = input("Category : ")
        if Category in accepted_categories:
            break
        else:
            print("Invalid Input")
    cursor.execute(
        """
        INSERT INTO expenses (item_name,expense_amount,expense_type)
        VALUES (?,?,?)
        """,
        (Item, Amount, Category)
    )
    conn.commit()
    print("Expense Saved")
cursor.close()
conn.close()

#     expense = {
#         "item": Item,
#         "amount": Amount,
#         "category": Category
#     }
#     expenses.append(expense)
# print(expenses)