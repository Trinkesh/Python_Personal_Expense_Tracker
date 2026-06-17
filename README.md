# 💰 Personal Expense Tracker (Python CLI)

A simple and beginner-friendly **command-line Personal Expense Tracker** built with **Python**. This application helps users record, organize, search, and analyze daily expenses while demonstrating core Python programming concepts.

## 🚀 Features

* ➕ Add new expenses with amount, category, and notes
* 📋 View all recorded expenses in a formatted table
* 📂 Group expenses by category with totals and averages
* 📅 Display monthly spending summaries
* 🔍 Search expenses using keywords in notes
* 🗑️ Delete expenses by selecting a row number
* 📊 View quick statistics, including:

  * Total spending
  * Current month's spending
  * Biggest expense
  * Top spending category
* 💾 Automatically saves data to a local JSON file

---

## 🛠️ Technologies Used

* Python 3
* JSON for persistent data storage
* File I/O
* Dictionaries and Lists
* Functions
* Exception Handling (`try` / `except`)
* List, Set, and Dictionary Comprehensions
* Object-Oriented Programming (basic concepts)
* `datetime` module
* `os` module

---

## 📁 Project Structure

```text
expense_tracker.py      # Main application
expenses.json           # Automatically created to store expense data
README.md               # Project documentation
```

---

## ▶️ How to Run

1. Clone the repository:

```bash
git clone https://github.com/<your-username>/<your-repository>.git
```

2. Navigate to the project folder:

```bash
cd <your-repository>
```

3. Run the application:

```bash
python expense_tracker.py
```

---

## 📌 Main Menu

```text
1. Add Expense
2. View All Expenses
3. View Expenses by Category
4. Monthly Summary
5. Search by Keyword
6. Delete an Expense
7. Quick Stats
0. Exit
```

---

## 💾 Data Storage

All expense records are stored locally in an `expenses.json` file. The file is automatically created on the first run and updated whenever changes are made.

Example record:

```json
{
  "date": "2026-06-17",
  "amount": 250.0,
  "category": "Food",
  "note": "Lunch"
}
```

---

## 📚 Python Concepts Demonstrated

* Variables and Data Types
* Functions and Modular Programming
* Lists and Dictionaries
* File Handling
* JSON Serialization
* Exception Handling
* List, Set, and Dictionary Comprehensions
* Lambda Functions
* Generator Expressions
* Menu-Driven Programs
* Basic Object-Oriented Programming
* Working with Dates and Times

---

## 🎯 Future Improvements

* Edit existing expenses
* Budget and spending limits
* Charts and visual reports
* CSV and Excel export
* Password protection
* GUI version using Tkinter or PyQt
* Web version using Flask or Django

---

## 🤝 Contributing

Contributions, suggestions, and improvements are welcome. Feel free to fork the repository and submit a pull request.

---

## 📄 License

This project is open source and available under the MIT License.

---

## 👨‍💻 Author

**Trinkesh Nimsarkar**

If you found this project useful, consider giving the repository a ⭐ on GitHub!
