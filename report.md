# Project Report: Productivity Management System Using Python

**Student Name:** Aditya Chauhan  
**Roll Number:** 2601060109  
**University:** K.R. Mangalam University  
**Course:** BCA (AI & Data Science) — Semester 1  
**Section:** A  
**Subject:** Python Programming and Problem Solving (`CSE101`)  
**Teacher:** Vibha Ma'am  
**Project Type:** Python Task & Productivity Tracking Application  

---

### 1. Objective & Problem Statement

As a student, it is easy to lose track of assignments, project deadlines, and daily work when everything is written down in different places. Without a clear list, it is also hard to see how much work is actually finished.

The objective of this project is to build a simple, menu-driven Python application (`productivity_manager.py`) where a user can add, view, update, delete, and search tasks, store them safely in files, and check productivity trends using statistics and charts.

---

### 2. Phase-Wise System Design & Implementation

**Phase 1: Planning & Data Design**
- Each task is stored as a Python dictionary inside a list, with 8 fields: `id`, `name`, `description`, `category`, `priority`, `due_date`, `status`, and `completed_date`.
- Categories support `Academic`, `Personal`, `Project`, or any custom category. Priorities are restricted to `High`, `Medium`, or `Low`, and statuses are restricted to `Pending`, `In Progress`, or `Completed`.
- `tasks.json` is used as the main storage file, and `tasks.csv` is exported alongside it so records can also be opened in Excel.

**Phase 2: Core Functionality & File Storage**
- `load_tasks()` reads `tasks.json` when the program starts and skips any broken or duplicate-ID records.
- `save_tasks()` writes the updated list to `tasks.json` using `json.dump()` and exports `tasks.csv` using Pandas (keeping column headers even if the task list is empty).
- `add_task()`, `display_task_list()`, `find_task_by_id()`, `update_task()`, `delete_task()`, and `search_tasks()` handle all task operations through the menu in `show_menu()` and `main()`.
- `get_next_id()` assigns unique IDs automatically so deleted IDs are not reused.

**Phase 3: Productivity Analysis & Visualization**
- `view_productivity_report()` uses a Pandas `DataFrame` to calculate total tasks, completed, pending, and in-progress counts, completion rate (`(completed / total) * 100`), category-wise counts, completed tasks per category, priority counts, and how many completed tasks were finished on or before their due date.
- `generate_charts()` uses Matplotlib to save four PNG charts:
  - `completed_vs_pending.png` — Pie chart showing `Completed`, `In Progress`, and `Pending` task percentages.
  - `tasks_by_category.png` — Bar chart showing the number of tasks in each category.
  - `tasks_by_priority.png` — Bar chart comparing `High`, `Medium`, and `Low` priority tasks.
  - `completion_over_time.png` — Line chart plotting completed tasks by their `completed_date` (or showing a message if no completion dates are recorded yet).

**Phase 4: Testing & Exception Handling**
- `get_valid_date()` checks dates with `datetime.strptime(..., "%Y-%m-%d")` inside a `try-except ValueError` block and asks again if the date is invalid.
- `get_valid_choice()` checks priority and status inputs case-insensitively and re-prompts on invalid choices.
- `update_task()` and `delete_task()` catch `ValueError` when a non-numeric Task ID is entered and display a clear message if the ID does not exist.
- `load_tasks()` and `save_tasks()` handle missing files (`os.path.exists`), corrupted JSON (`json.JSONDecodeError`), and file write errors (`OSError`) without crashing.
- Menu choices outside `1–8` show an invalid choice message and return to the menu.

---

### 3. Sample Execution Results & Analysis

Using the 5 sample tasks stored in `tasks.json` and `tasks.csv`:
- **Total Tasks:** 5
- **Completed Tasks:** 2 (`Capstone data handling`, `Capstone web development` — both completed on `2026-12-03`)
- **In Progress Tasks:** 2 (`Communication skills presentation`, `Maths worksheet`)
- **Pending Tasks:** 1 (`Capstone submission Python`)
- **Completion Rate:** `40.0%`
- **Category Breakdown:** `Project` (3 tasks, 2 completed), `Academic` (2 tasks, 0 completed)
- **Priority Breakdown:** `High` (4 tasks), `Medium` (1 task), `Low` (0 tasks)
- **Completed On/Before Due Date:** `2 of 2`

**Observations:**
- Most of the workload (4 out of 5 tasks) is marked `High` priority, so prioritizing urgent deadlines is important.
- Both completed tasks belong to the `Project` category and were finished before their `2026-12-04` due date, while both `Academic` tasks are still in progress.

---

### 4. Conclusion & Future Enhancements

This project meets all assignment requirements in a single, easy-to-follow Python file. It gave practical experience with Python dictionaries and lists, file handling with JSON and CSV, input validation, Pandas summaries, and Matplotlib charts.

In the future, this application could be improved by adding deadline reminder alerts, recurring tasks, and a simple graphical user interface (GUI).
