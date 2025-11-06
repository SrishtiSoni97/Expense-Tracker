"""
============================================================
PROJECT TITLE : Personal Expense Tracker
AUTHOR        : Srishti Chourasia
DESCRIPTION   : A mini project using Python and SQLite that 
                helps users record, view, and analyze their 
                daily expenses with category-wise breakdown.
TECH STACK    : Python, SQLite3, Matplotlib
============================================================
"""

import sqlite3
import datetime
import matplotlib.pyplot as plt

# ============================================================
# STEP 1: DATABASE CONNECTION
# ============================================================
# Connect to SQLite database (creates one if not present)
conn = sqlite3.connect('expense_tracker.db')
cur = conn.cursor()

# ============================================================
# STEP 2: CREATE TABLE (if not exists)
# ============================================================
cur.execute('''CREATE TABLE IF NOT EXISTS expenses (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    date TEXT,
    category TEXT,
    amount REAL,
    note TEXT
)''')
conn.commit()


# ============================================================
# STEP 3: ADD EXPENSE FUNCTION
# ============================================================
def add_expense(category, amount, note=""):
    """Add a new expense record into the database"""
    date = datetime.date.today().strftime("%Y-%m-%d")
    cur.execute("INSERT INTO expenses (date, category, amount, note) VALUES (?, ?, ?, ?)",
                (date, category, amount, note))
    conn.commit()
    print("✅ Expense added successfully!\n")


# ============================================================
# STEP 4: VIEW ALL EXPENSES
# ============================================================
def view_expenses():
    """Fetch and display all expenses"""
    cur.execute("SELECT * FROM expenses ORDER BY date DESC")
    records = cur.fetchall()
    if records:
        print("\n🧾 ALL EXPENSES:")
        print("-" * 60)
        for row in records:
            print(f"ID: {row[0]} | Date: {row[1]} | Category: {row[2]} | Amount: ₹{row[3]} | Note: {row[4]}")
    else:
        print("⚠️ No expenses found.\n")


# ============================================================
# STEP 5: DELETE EXPENSE
# ============================================================
def delete_expense(expense_id):
    """Delete an expense by ID"""
    cur.execute("DELETE FROM expenses WHERE id=?", (expense_id,))
    conn.commit()
    print("🗑️ Expense deleted successfully!\n")


# ============================================================
# STEP 6: MONTHLY SUMMARY
# ============================================================
def monthly_summary():
    """Calculate total spending for the current month"""
    cur.execute("SELECT SUM(amount) FROM expenses WHERE strftime('%Y-%m', date) = strftime('%Y-%m', 'now')")
    total = cur.fetchone()[0]
    print(f"\n💰 Total spent this month: ₹{total if total else 0}\n")


# ============================================================
# STEP 7: CATEGORY-WISE ANALYSIS
# ============================================================
def category_analysis():
    """Display top 3 categories and show a pie chart"""
    cur.execute("SELECT category, SUM(amount) FROM expenses GROUP BY category ORDER BY SUM(amount) DESC LIMIT 3")
    data = cur.fetchall()
    if not data:
        print("⚠️ No expense data available for analysis.\n")
        return

    categories, amounts = zip(*data)
    print("\n📊 Top Spending Categories:")
    for cat, amt in data:
        print(f"{cat}: ₹{amt}")

    # Visualization
    plt.pie(amounts, labels=categories, autopct="%1.1f%%", startangle=90)
    plt.title("Top 3 Spending Categories")
    plt.show()


# ============================================================
# STEP 8: VIEW EXPENSES BETWEEN DATES (UNIQUE FEATURE)
# ============================================================
def view_between_dates(start_date, end_date):
    """View all expenses between two given dates"""
    cur.execute("SELECT * FROM expenses WHERE date BETWEEN ? AND ? ORDER BY date ASC", (start_date, end_date))
    records = cur.fetchall()
    if records:
        print(f"\n📅 Expenses from {start_date} to {end_date}:")
        print("-" * 60)
        for row in records:
            print(f"ID: {row[0]} | Date: {row[1]} | Category: {row[2]} | Amount: ₹{row[3]} | Note: {row[4]}")
    else:
        print("⚠️ No records found in this date range.\n")


# ============================================================
# STEP 9: INSERT SAMPLE DATA (OPTIONAL)
# ============================================================
def insert_sample_data():
    """Insert a few sample records (run once for demo)"""
    today = datetime.date.today().strftime("%Y-%m-%d")
    sample_expenses = [
        (today, 'Food', 250.0, 'Lunch at canteen'),
        (today, 'Travel', 120.0, 'Cab to university'),
        (today, 'Bills', 600.0, 'Electricity payment'),
        (today, 'Shopping', 900.0, 'Bought clothes'),
        (today, 'Entertainment', 300.0, 'Netflix subscription')
    ]
    cur.executemany("INSERT INTO expenses (date, category, amount, note) VALUES (?, ?, ?, ?)", sample_expenses)
    conn.commit()
    print("💾 Sample data inserted successfully!\n")
# Uncomment the next line ONLY ONCE to preload data:
# insert_sample_data()


# ============================================================
# STEP 10: MENU-DRIVEN INTERFACE
# ============================================================
def menu():
    """Menu-driven interface"""
    while True:
        print("\n===== PERSONAL EXPENSE TRACKER =====")
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. Delete Expense")
        print("4. Monthly Summary")
        print("5. Category Analysis")
        print("6. View Expenses Between Dates")
        print("7. Exit")

        choice = input("\nEnter your choice (1-7): ")

        if choice == '1':
            category = input("Enter category (Food/Travel/Bills/etc): ")
            try:
                amount = float(input("Enter amount: ₹"))
            except ValueError:
                print("⚠️ Invalid amount. Please enter a number.\n")
                continue
            note = input("Enter note (optional): ")
            add_expense(category, amount, note)

        elif choice == '2':
            view_expenses()

        elif choice == '3':
            try:
                expense_id = int(input("Enter expense ID to delete: "))
                delete_expense(expense_id)
            except ValueError:
                print("⚠️ Invalid ID. Please enter a number.\n")

        elif choice == '4':
            monthly_summary()

        elif choice == '5':
            category_analysis()

        elif choice == '6':
            print("\n📅 Enter date range (YYYY-MM-DD)")
            start_date = input("Start date: ")
            end_date = input("End date: ")
            view_between_dates(start_date, end_date)

        elif choice == '7':
            print("Exiting... 💼 Have a great day!")
            break

        else:
            print("⚠️ Invalid choice. Please try again.\n")


# ============================================================
# STEP 11: RUN PROGRAM
# ============================================================
if __name__ == "__main__":
    menu()
    conn.close()
