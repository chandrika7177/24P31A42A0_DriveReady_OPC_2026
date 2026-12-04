# SmartOPC — Business Assistant Agent

## 1. Project Overview
SmartOPC is a beginner-friendly, command-line business assistant prototype for a One Person Company (OPC). Day 2 introduces the assistant and its basic rule-based responses.

## 2. Objectives
- Create a simple business assistant named SmartOPC.
- Respond to greetings and basic OPC/business questions.
- Show users the supported topics and exit safely.

## 3. Technologies Used
- Python 3
- Command-line input/output
- Rule-based keyword matching

## 4. Key Concepts Implemented
- Functions and conditional statements
- String normalization with `lower()` and `strip()`
- A loop for continuous interaction
- A `main()` entry point

## 5. Setup and Run
1. Install Python 3.
2. Open this folder in VS Code.
3. In the terminal, run:
   ```bash
   python task.py
   ```
4. Type a message. Enter `help` to see supported topics; enter `exit` or `quit` to stop.

## 6. Example
```text
You: hello
SmartOPC: Hello! I am SmartOPC, your business assistant.
You: help
SmartOPC: Try asking about OPC, customers, tasks, or expenses.
```

## 7. Limitations
This is a rule-based prototype, not an LLM. It does not save data or connect to a database. Its responses are intentionally limited to the rules in the code.

## 8. Final Outcome
A working first version of SmartOPC that can interact with a user through the terminal.
