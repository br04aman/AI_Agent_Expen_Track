import os
from datetime import datetime, timedelta
from dotenv import load_dotenv

# Load environment variables (if needed for future APIs)
load_dotenv()

# ---------- Global state ----------
expenses = []
stats = {
    "total_expenses": 0,
    "total_amount": 0.0,
    "last_added": None
}

# ---------- Helper: add expense ----------
def add_expense(category: str, amount: float):
    entry = {
        "category": category,
        "amount": amount,
        "timestamp": datetime.now()
    }
    expenses.append(entry)
    stats["total_expenses"] += 1
    stats["total_amount"] += amount
    stats["last_added"] = entry["timestamp"].isoformat()

# ---------- Helper: summarize ----------
def summarize(period: str = "weekly"):
    if not expenses:
        print(f"No expenses recorded yet.")
        return

    summary = {}
    total = 0.0

    if period == "weekly":
        # Group by ISO week number (YYYY-WW)
        for e in expenses:
            week_key = f"{e['timestamp'].year}-W{e['timestamp'].isocalendar()[1]}"
            summary[week_key] = summary.get(week_key, 0.0) + e["amount"]
            total += e["amount"]

        print("\n📊 Weekly Expense Summary")
        for week, amt in summary.items():
            print(f"  {week}: ₹{amt:.2f}")
        print(f"  Total across weeks: ₹{total:.2f}")

    elif period == "monthly":
        # Group by month (YYYY-MM)
        for e in expenses:
            month_key = e['timestamp'].strftime("%Y-%m")
            summary[month_key] = summary.get(month_key, 0.0) + e["amount"]
            total += e["amount"]

        print("\n📊 Monthly Expense Summary")
        for month, amt in summary.items():
            print(f"  {month}: ₹{amt:.2f}")
        print(f"  Total across months: ₹{total:.2f}")

    else:
        print("❌ Invalid period. Choose 'weekly' or 'monthly'.")


# ---------- Main ----------
def main():
    print("💰 Personal Expense Tracker")
    print("Track your daily expenses and view weekly/monthly summaries.\n")

    while True:
        print("\nOptions:")
        print("1. Add Expense")
        print("2. Weekly Summary")
        print("3. Monthly Summary")
        print("4. Exit")

        choice = input("Enter your choice [1-4]: ").strip()

        if choice == "1":
            category = input("Enter category (e.g., food, rent, travel): ").strip().lower()
            try:
                amount = float(input("Enter amount: ").strip())
                add_expense(category, amount)
                print(f"✅ Added {category} expense of ₹{amount:.2f}")
            except ValueError:
                print("❌ Invalid amount. Please enter a number.")

        elif choice == "2":
            summarize("weekly")

        elif choice == "3":
            summarize("monthly")

        elif choice == "4":
            print("\n--- SESSION SUMMARY ---")
            print(f"📝 Total expenses recorded: {stats['total_expenses']}")
            print(f"💵 Total amount spent: ₹{stats['total_amount']:.2f}")
            print("👋 Goodbye!")
            break

        else:
            print("❌ Invalid choice. Please enter a number between 1-4.")

if __name__ == "__main__":
    main()
