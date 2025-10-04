from flask import Flask, render_template, request, jsonify
from datetime import datetime
import json

app = Flask(__name__)

# Global state (in memory - could be replaced with a database)
expenses = []
stats = {
    "total_expenses": 0,
    "total_amount": 0.0,
    "last_added": None
}

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/expenses', methods=['GET'])
def get_expenses():
    return jsonify(expenses)

@app.route('/api/expenses', methods=['POST'])
def add_expense():
    data = request.get_json()
    entry = {
        "category": data['category'],
        "amount": float(data['amount']),
        "timestamp": datetime.now().isoformat()
    }
    expenses.append(entry)
    stats["total_expenses"] += 1
    stats["total_amount"] += entry["amount"]
    stats["last_added"] = entry["timestamp"]
    return jsonify({"success": True, "expense": entry})

@app.route('/api/summary/<period>')
def get_summary(period):
    if not expenses:
        return jsonify({"message": "No expenses recorded yet"})

    summary = {}
    total = 0.0

    for e in expenses:
        timestamp = datetime.fromisoformat(e['timestamp'])
        if period == "weekly":
            key = f"{timestamp.year}-W{timestamp.isocalendar()[1]}"
        else:  # monthly
            key = timestamp.strftime("%Y-%m")
        summary[key] = summary.get(key, 0.0) + e["amount"]
        total += e["amount"]

    return jsonify({
        "summary": summary,
        "total": total
    })

if __name__ == '__main__':
    app.run(debug=True)