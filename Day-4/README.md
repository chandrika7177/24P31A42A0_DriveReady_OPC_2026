# SmartOPC — Task Planning Agent

## 1. Project Overview
Day 4 adds task planning. A user can create tasks with a priority and deadline, view the task list, and ask SmartOPC to recommend the next task.

## 2. Objectives
- Record task title, priority, and deadline.
- Sort tasks by priority (high, medium, low), then deadline.
- Recommend the next task.
- Handle invalid priority values safely.

## 3. Technologies Used
- Python 3
- Lists and dictionaries
- Sorting with a custom key

## 4. Commands
- `add` — prompts for task details
- `next` — recommends the next task
- `list` — displays saved tasks
- `exit` — quits

## 5. Setup and Run
```bash
python task.py
```

## 6. Key Concepts Implemented
- Function-based task operations
- Priority ranking
- Sorting and formatted output
- Basic validation

## 7. Limitations
The task list is in memory only. Deadlines are sorted as `YYYY-MM-DD` text, so enter dates in that format for correct ordering.

## 8. Final Outcome
A task-planning feature that helps organize work and choose a next task using priority and deadline.
