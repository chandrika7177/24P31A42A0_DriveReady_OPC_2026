# SmartOPC — Customer Management Agent

## 1. Project Overview
Day 3 extends SmartOPC with an in-memory customer list. Users can add customer names and contact details, list saved customers, and search by name.

## 2. Objectives
- Add customer records.
- Display all records.
- Search customer names without case sensitivity.
- Validate command formats and required fields.

## 3. Technologies Used
- Python 3
- Lists and dictionaries
- String processing

## 4. Commands
- `add|name|contact` — add a customer
- `list` — show all customers
- `search|name` — search by name
- `help` — show commands
- `exit` — quit

## 5. Setup and Run
```bash
python task.py
```
Run the command from the Day-3 folder in the VS Code terminal.

## 6. Example
```text
> add|Ravi|9876543210
Customer added.
> search|Ravi
Ravi — 9876543210
```

## 7. Key Concepts Implemented
- List of dictionaries
- Functions for add, list, and search
- Input validation and formatted output

## 8. Limitations
Records are stored only in memory and disappear when the program exits. No external LLM or database is used.

## 9. Final Outcome
A simple customer-management feature that can be incorporated into the integrated SmartOPC agent.
