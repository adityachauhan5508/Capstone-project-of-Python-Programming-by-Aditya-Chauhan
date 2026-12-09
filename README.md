# Productivity Management System

**Student Name:** Aditya Chauhan  
**Roll Number:** 2601060109  
**University:** K.R. Mangalam University  
**Course:** BCA (AI & Data Science) — Semester 1, Section A  
**Subject:** Python Programming and Problem Solving (`CSE101`)  
**Teacher:** Vibha Ma'am  

---

## Introduction

This is a simple, menu-driven Python project built to manage daily tasks, track deadlines, save records in JSON and CSV files, and view productivity summaries and charts. Everything runs from a single Python script (`productivity_manager.py`).

---

## Main Features

- **Add New Task:** Enter task name, optional description, category (`Academic`, `Personal`, `Project`, or custom), priority (`High`, `Medium`, `Low`), due date (`YYYY-MM-DD`), status (`Pending`, `In Progress`, `Completed`), and completion date if completed.
- **View All Tasks:** Print all saved tasks in a readable table.
- **Update Task:** Edit any field of an existing task using its Task ID (press Enter to keep old values).
- **Delete Task:** Remove a task by ID after confirming `y/n`.
- **Search Task:** Search tasks by keyword in the name, description, or category.
- **View Productivity Report:** Display task counts, completion rate, category breakdown, priority breakdown, and on-time completions.
- **Generate Charts:** Create four `.png` charts from the current tasks.
- **Auto-Save:** Save all changes to `tasks.json` and `tasks.csv`.

---

## Technologies Used

- **Python 3** (built-in modules: `json`, `os`, `datetime`)
- **Pandas** (used for productivity statistics and exporting `tasks.csv`)
- **Matplotlib** (used for generating the four PNG charts)

---

## Project Folder Structure

```text
Productivity-Management-System/
├── screenshots/
├── completed_vs_pending.png
├── completion_over_time.png
├── productivity_manager.py
├── README.md
├── report.md
├── tasks.csv
├── tasks.json
├── tasks_by_category.png
└── tasks_by_priority.png
```

---

## Installation & Running the Project

1. Open the project folder in VS Code or PowerShell:
   ```powershell
   cd "Productivity-Management-System"
   ```
2. Install the required libraries:
   ```powershell
   pip install pandas matplotlib
   ```
3. Run the application:
   ```powershell
   python productivity_manager.py
   ```

---

## How to Use

When the program starts, it loads existing tasks from `tasks.json` and shows a numbered menu:

1. **Add New Task** — Add a task with validated priority, status, and date.
2. **View All Tasks** — Show all tasks currently stored.
3. **Update Task** — Pick a task by ID and update its details or status.
4. **Delete Task** — Pick a task by ID and confirm deletion.
5. **Search Task** — Enter a keyword to find matching tasks.
6. **View Productivity Report** — See summary numbers and completion rate.
7. **Generate Charts** — Save `completed_vs_pending.png`, `tasks_by_category.png`, `tasks_by_priority.png`, and `completion_over_time.png`.
8. **Exit** — Save all records and close the program.

---

## Screenshots

The `screenshots/` folder contains outputs captured while running the application:

- `screenshots/01_main_menu.png` — Main menu screen
- `screenshots/02_view_tasks.png` — Viewing all saved tasks
- `screenshots/03_add_task.png` — Adding a new task
- `screenshots/04_update_task.png` — Updating an existing task
- `screenshots/05_delete_task.png` — Deleting a task with confirmation
- `screenshots/06_search_tasks.png` — Searching tasks by keyword
- `screenshots/07_productivity_report.png` — Terminal productivity report
- `screenshots/08_charts.png` — Chart generation output and chart previews
- `screenshots/09_invalid_menu.png` — Invalid menu option handling
- `screenshots/10_invalid_date.png` — Invalid date format handling
- `screenshots/11_invalid_task_id.png` — Invalid and missing Task ID handling
- `screenshots/12_data_persistence.png` — Saved tasks loading after restart

---

## Conclusion

This project brings together basic Python programming, file handling (`JSON` and `CSV`), input validation, Pandas data analysis, and Matplotlib charts in one beginner-friendly application.
