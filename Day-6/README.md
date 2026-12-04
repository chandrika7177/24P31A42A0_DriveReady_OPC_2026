# SmartOPC — Integrated Business Assistant Agent

## 1. Project Overview
Day 6 combines the earlier SmartOPC features into one command-driven program: customer management, task planning, expense tracking, and a summary report.

## 2. Objectives
- Manage customer records.
- Add and prioritize tasks.
- Record expenses and summarize spending.
- Provide a combined business overview from one interface.

## 3. Technologies Used
- Python 3
- Functions, lists, and dictionaries
- Sorting, aggregation, and input validation
- Command-line interface

## 4. Supported Commands
- `customer|name|contact`
- `task|title|priority|deadline`
- `expense|amount|category`
- `customers`
- `tasks`
- `next`
- `report`
- `help`
- `exit`

## 5. Setup and Run
```bash
python task.py
```
Use `YYYY-MM-DD` for task deadlines and `high`, `medium`, or `low` for priority.

## 6. Key Concepts Implemented
- Integration of multiple features
- Shared in-memory data collections
- Priority-based task recommendation
- Expense totals and category grouping
- Input validation and error messages

## 7. Example
```text
> customer|Ravi|9876543210
Customer saved.
> task|Prepare invoice|high|2026-12-02
Task saved.
> expense|250|Office supplies
Expense saved.
> report
Customers: 1
Tasks: 1
Total expenses: ₹250.00
Next recommended task: Prepare invoice
```

## 8. Limitations
This is a rule-based local prototype. Data is stored in memory and disappears when the program exits. It does not use an external LLM, database, or live business service.

## 9. Final Outcome
A single SmartOPC command-line prototype that integrates customer, task, and expense management.
