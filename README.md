# Python Finance System Backend

## 📌 Description

This project is a backend system developed using Flask to manage financial transactions such as income and expenses. It provides REST APIs for performing CRUD operations, filtering, sorting, and generating financial summaries.

The system is designed to demonstrate clean backend architecture, proper data handling, and logical processing of financial records.

---

## 🚀 Features

* Create, Read, Update, Delete (CRUD) transactions
* Filter transactions by category and type
* Sort transactions by amount or date
* Financial summary (total income, total expense, balance)
* Monthly summary of transactions
* Category-wise analysis
* Input validation and error handling
* Simple and clean API structure

---

## 🛠️ Tech Stack

* Python
* Flask
* SQLite
* SQLAlchemy

---

## ▶️ How to Run the Project

### Step 1: Install Dependencies

```
pip install -r requirements.txt
```

### Step 2: Run the Application

```
python app.py
```

### Step 3: Open in Browser

```
http://127.0.0.1:5000/
```

---

## 📊 Sample Data (Without Postman)

To quickly add sample transactions, open:

```
http://127.0.0.1:5000/add-sample
```

This will automatically insert sample income and expense data into the database.

---

## 🔗 API Endpoints

### ➤ Transactions

* **GET /transactions**
  Retrieve all transactions

* **POST /transactions**
  Add a new transaction

* **PUT /transactions/<id>**
  Update an existing transaction

* **DELETE /transactions/<id>**
  Delete a transaction

---

### ➤ Filtering & Sorting

* `/transactions?type=income` → Filter by type
* `/transactions?category=food` → Filter by category
* `/transactions?sort=amount` → Sort by amount
* `/transactions?sort=date` → Sort by date

---

## 📈 Summary APIs

* **GET /summary**
  Returns total income, total expense, and balance

* **GET /summary/monthly**
  Returns monthly grouped financial data

* **GET /summary/category**
  Returns category-wise totals

---

## 🧪 Sample API Request

### POST /transactions

```json
{
  "amount": 1000,
  "type": "income",
  "category": "salary",
  "date": "2026-04-05",
  "notes": "monthly salary"
}
```

---

## ✅ Sample API Response

```json
{
  "message": "Transaction added successfully",
  "data": {
    "amount": 1000,
    "type": "income",
    "category": "salary"
  }
}
```

---

## ⚠️ Notes

* The project uses SQLite for simplicity
* No authentication is implemented (kept simple as per assignment scope)
* Designed to be clean, maintainable, and easy to understand

---

## 📌 Conclusion

This project demonstrates backend development skills using Python and Flask, including API design, database integration, validation, and financial data analysis.

---

## 👩‍💻 Author

Poojitha Chirunomula
