from flask import Flask, request, jsonify
from models import db, Transaction

app = Flask(__name__)

# -------------------------
# Database Config
# -------------------------
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)

with app.app_context():
    db.create_all()

# -------------------------
# Home Route
# -------------------------
@app.route('/')
def home():
    return "Finance Backend Running Successfully 🚀"

# -------------------------
# Add Sample Data (No Postman Needed)
# -------------------------
@app.route('/add-sample')
def add_sample():
    t1 = Transaction(amount=1000, type="income", category="salary", date="2026-04-05", notes="salary")
    t2 = Transaction(amount=200, type="expense", category="food", date="2026-04-05", notes="lunch")

    db.session.add(t1)
    db.session.add(t2)
    db.session.commit()

    return "Sample data added successfully"

# -------------------------
# Validation Function
# -------------------------
def validate_transaction(data):
    if not data:
        return "No data provided"

    if "amount" not in data or data["amount"] <= 0:
        return "Amount must be greater than 0"

    if data.get("type") not in ["income", "expense"]:
        return "Type must be 'income' or 'expense'"

    return None

# -------------------------
# Create Transaction
# -------------------------
@app.route('/transactions', methods=['POST'])
def add_transaction():
    data = request.json

    error = validate_transaction(data)
    if error:
        return jsonify({"error": error}), 400

    transaction = Transaction(
        amount=data["amount"],
        type=data["type"],
        category=data.get("category"),
        date=data.get("date"),
        notes=data.get("notes")
    )

    db.session.add(transaction)
    db.session.commit()

    return jsonify({
        "message": "Transaction added successfully",
        "data": data
    }), 201

# -------------------------
# Get Transactions (Filter + Sort)
# -------------------------
@app.route('/transactions', methods=['GET'])
def get_transactions():
    category = request.args.get('category')
    t_type = request.args.get('type')
    sort = request.args.get('sort')

    query = Transaction.query

    # Filtering
    if category:
        query = query.filter_by(category=category)

    if t_type:
        query = query.filter_by(type=t_type)

    # Sorting
    if sort == "amount":
        query = query.order_by(Transaction.amount)
    elif sort == "date":
        query = query.order_by(Transaction.date)

    transactions = query.all()

    result = []
    for t in transactions:
        result.append({
            "id": t.id,
            "amount": t.amount,
            "type": t.type,
            "category": t.category,
            "date": t.date,
            "notes": t.notes
        })

    return jsonify({
        "count": len(result),
        "transactions": result
    })

# -------------------------
# Update Transaction
# -------------------------
@app.route('/transactions/<int:id>', methods=['PUT'])
def update_transaction(id):
    transaction = Transaction.query.get(id)

    if not transaction:
        return jsonify({"error": "Transaction not found"}), 404

    data = request.json

    transaction.amount = data.get("amount", transaction.amount)
    transaction.type = data.get("type", transaction.type)
    transaction.category = data.get("category", transaction.category)
    transaction.date = data.get("date", transaction.date)
    transaction.notes = data.get("notes", transaction.notes)

    db.session.commit()

    return jsonify({"message": "Transaction updated successfully"})

# -------------------------
# Delete Transaction
# -------------------------
@app.route('/transactions/<int:id>', methods=['DELETE'])
def delete_transaction(id):
    transaction = Transaction.query.get(id)

    if not transaction:
        return jsonify({"error": "Transaction not found"}), 404

    db.session.delete(transaction)
    db.session.commit()

    return jsonify({"message": "Transaction deleted successfully"})

# -------------------------
# Summary (Income, Expense, Balance)
# -------------------------
@app.route('/summary', methods=['GET'])
def summary():
    transactions = Transaction.query.all()

    total_income = sum(t.amount for t in transactions if t.type == "income")
    total_expense = sum(t.amount for t in transactions if t.type == "expense")

    return jsonify({
        "total_income": total_income,
        "total_expense": total_expense,
        "balance": total_income - total_expense
    })

# -------------------------
# Monthly Summary
# -------------------------
@app.route('/summary/monthly', methods=['GET'])
def monthly_summary():
    transactions = Transaction.query.all()

    monthly_data = {}

    for t in transactions:
        if t.date:
            month = t.date[:7]

            if month not in monthly_data:
                monthly_data[month] = {"income": 0, "expense": 0}

            if t.type == "income":
                monthly_data[month]["income"] += t.amount
            else:
                monthly_data[month]["expense"] += t.amount

    return jsonify(monthly_data)

# -------------------------
# Category Summary
# -------------------------
@app.route('/summary/category', methods=['GET'])
def category_summary():
    transactions = Transaction.query.all()

    category_data = {}

    for t in transactions:
        if t.category:
            if t.category not in category_data:
                category_data[t.category] = 0

            category_data[t.category] += t.amount

    return jsonify(category_data)

# -------------------------
# Run Server
# -------------------------
if __name__ == '__main__':
    app.run(debug=True)