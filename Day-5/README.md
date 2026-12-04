# SmartOPC — Expense Tracking Agent

## 1. Project Overview
Day 5 adds expense tracking. Users can record expenses with an amount, category, and optional note, then view the total and category-wise summary.

## 2. Objectives
- Record expenses in Indian rupees.
- Validate that the amount is positive and numeric.
- Calculate overall and category totals.
- Display a readable expense report.

## 3. Technologies Used
- Python 3
- Lists and dictionaries
- Numeric conversion and aggregation

## 4. Commands
- `add` — enter amount, category, and note
- `report` — display expense totals
- `exit` — quit

## 5. Setup and Run
```bash
python task.py
```

## 6. Key Concepts Implemented
- `float()` conversion and error handling
- Summation and category grouping
- Currency formatting

## 7. Limitations
Expenses are held in memory and are cleared when the program exits. This prototype does not connect to a bank, payment service, or database.

## 8. Final Outcome
A basic expense tracker with total spending and category-wise reporting.
