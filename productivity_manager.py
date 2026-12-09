"""
Productivity Management System
A beginner-friendly, menu-driven Python application to manage tasks,
store records in JSON and CSV files, analyze productivity with Pandas,
and generate visual charts with Matplotlib.
"""

import json
import os
from datetime import datetime

import matplotlib.pyplot as plt
import pandas as pd

# File paths for persistent storage
JSON_FILE = "tasks.json"
CSV_FILE = "tasks.csv"

# Standard field order for CSV export
TASK_FIELDS = [
    "id",
    "name",
    "description",
    "category",
    "priority",
    "due_date",
    "status",
    "completed_date",
]

# Allowed choices for validation
CATEGORIES = ["Academic", "Personal", "Project"]
PRIORITIES = ["High", "Medium", "Low"]
STATUSES = ["Pending", "In Progress", "Completed"]


def load_tasks(filename=JSON_FILE):
    """Load tasks from a JSON file and validate each record."""
    if not os.path.exists(filename):
        print(f"Note: '{filename}' not found. Starting with an empty task list.")
        return []

    try:
        with open(filename, "r", encoding="utf-8") as file:
            data = json.load(file)
    except (json.JSONDecodeError, OSError) as error:
        print(f"Error reading '{filename}': {error}. Starting with an empty task list.")
        return []

    if not isinstance(data, list):
        print(f"Error: '{filename}' does not contain a valid task list. Starting fresh.")
        return []

    valid_tasks = []
    seen_ids = set()
    skipped = 0

    for item in data:
        if not isinstance(item, dict):
            skipped += 1
            continue

        required_keys = ["id", "name", "category", "priority", "due_date", "status"]
        if not all(key in item and str(item[key]).strip() != "" for key in required_keys):
            skipped += 1
            continue

        # Validate integer task ID and prevent duplicate IDs
        try:
            task_id = int(item["id"])
        except (ValueError, TypeError):
            skipped += 1
            continue

        if task_id in seen_ids:
            skipped += 1
            continue

        if item["priority"] not in PRIORITIES or item["status"] not in STATUSES:
            skipped += 1
            continue

        # Validate due_date format
        try:
            datetime.strptime(str(item["due_date"]), "%Y-%m-%d")
        except ValueError:
            skipped += 1
            continue

        # Validate completed_date if present
        comp_date = item.get("completed_date")
        if comp_date is not None and str(comp_date).strip() != "":
            try:
                datetime.strptime(str(comp_date), "%Y-%m-%d")
            except ValueError:
                comp_date = None
        else:
            comp_date = None

        clean_task = {
            "id": task_id,
            "name": str(item["name"]).strip(),
            "description": str(item.get("description", "")).strip(),
            "category": str(item["category"]).strip(),
            "priority": item["priority"],
            "due_date": str(item["due_date"]).strip(),
            "status": item["status"],
            "completed_date": comp_date,
        }
        seen_ids.add(task_id)
        valid_tasks.append(clean_task)

    if skipped > 0:
        print(f"Warning: Skipped {skipped} invalid or corrupted record(s) from '{filename}'.")

    return valid_tasks


def save_tasks(tasks, json_filename=JSON_FILE, csv_filename=CSV_FILE):
    """Save all tasks to both JSON and CSV files."""
    try:
        with open(json_filename, "w", encoding="utf-8") as file:
            json.dump(tasks, file, indent=4)
    except OSError as error:
        print(f"Error saving JSON file '{json_filename}': {error}")

    try:
        if tasks:
            df = pd.DataFrame(tasks)[TASK_FIELDS]
        else:
            df = pd.DataFrame(columns=TASK_FIELDS)
        df.to_csv(csv_filename, index=False)
    except OSError as error:
        print(f"Error exporting CSV file '{csv_filename}': {error}")


def get_next_id(tasks):
    """Return the next unique integer Task ID."""
    if not tasks:
        return 1
    return max(task["id"] for task in tasks) + 1


def get_valid_date(prompt="Enter due date (YYYY-MM-DD): "):
    """Prompt the user until a valid YYYY-MM-DD date is entered."""
    while True:
        date_text = input(prompt).strip()
        try:
            parsed_date = datetime.strptime(date_text, "%Y-%m-%d")
            return parsed_date.strftime("%Y-%m-%d")
        except ValueError:
            print("Invalid date! Please enter date in YYYY-MM-DD format (e.g., 2026-12-05).")


def get_valid_choice(prompt, valid_options):
    """Prompt the user until one of the allowed options is entered (case-insensitive)."""
    option_map = {option.lower(): option for option in valid_options}
    while True:
        user_input = input(prompt).strip().lower()
        if user_input in option_map:
            return option_map[user_input]
        print(f"Invalid choice! Please select from: {', '.join(valid_options)}")


def add_task(tasks):
    """Collect task details from the user, validate them, and save the new task."""
    print("\n--- Add New Task ---")

    while True:
        name = input("Enter task name: ").strip()
        if name:
            break
        print("Task name cannot be empty. Please try again.")

    description = input("Enter description (optional): ").strip()

    raw_category = input("Enter category (Academic / Personal / Project or custom): ").strip()
    if not raw_category:
        category = "Academic"
    else:
        category_map = {cat.lower(): cat for cat in CATEGORIES}
        category = category_map.get(raw_category.lower(), raw_category.title())

    priority = get_valid_choice("Enter priority (High / Medium / Low): ", PRIORITIES)
    due_date = get_valid_date("Enter due date (YYYY-MM-DD): ")
    status = get_valid_choice("Enter status (Pending / In Progress / Completed): ", STATUSES)

    completed_date = None
    if status == "Completed":
        completed_date = get_valid_date("Enter completion date (YYYY-MM-DD): ")

    new_task = {
        "id": get_next_id(tasks),
        "name": name,
        "description": description,
        "category": category,
        "priority": priority,
        "due_date": due_date,
        "status": status,
        "completed_date": completed_date,
    }

    tasks.append(new_task)
    save_tasks(tasks)
    print(f"Task #{new_task['id']} '{name}' added successfully!")


def display_task_list(task_list):
    """Display a formatted table of tasks in the terminal."""
    if not task_list:
        print("\nNo tasks found to display.")
        return

    print("\nID | Task Name | Category | Priority | Due Date | Status | Completed Date")
    print("-" * 82)
    for task in task_list:
        comp_date = task.get("completed_date") or "-"
        print(
            f"{task['id']} | {task['name']} | {task['category']} | "
            f"{task['priority']} | {task['due_date']} | {task['status']} | {comp_date}"
        )
        if task.get("description"):
            print(f"     Description: {task['description']}")


def find_task_by_id(tasks, task_id):
    """Return the task dictionary matching task_id, or None if not found."""
    for task in tasks:
        if task["id"] == task_id:
            return task
    return None


def update_task(tasks):
    """Update fields of an existing task selected by its Task ID."""
    if not tasks:
        print("\nNo tasks available to update.")
        return

    display_task_list(tasks)
    raw_id = input("\nEnter Task ID to update: ").strip()
    try:
        task_id = int(raw_id)
    except ValueError:
        print("Invalid ID! Please enter a numeric Task ID.")
        return

    task = find_task_by_id(tasks, task_id)
    if task is None:
        print(f"Task with ID {task_id} not found.")
        return

    print(f"\nUpdating Task #{task['id']} ('{task['name']}'). Press Enter to keep current value.")

    new_name = input(f"New task name [{task['name']}]: ").strip()
    if new_name:
        task["name"] = new_name

    new_desc = input(f"New description [{task.get('description', '')}]: ").strip()
    if new_desc:
        task["description"] = new_desc

    new_cat = input(f"New category [{task['category']}]: ").strip()
    if new_cat:
        category_map = {cat.lower(): cat for cat in CATEGORIES}
        task["category"] = category_map.get(new_cat.lower(), new_cat.title())

    new_prio = input(f"New priority (High/Medium/Low) [{task['priority']}]: ").strip()
    if new_prio:
        prio_map = {p.lower(): p for p in PRIORITIES}
        if new_prio.lower() in prio_map:
            task["priority"] = prio_map[new_prio.lower()]
        else:
            print("Invalid priority entered; keeping previous priority.")

    new_date = input(f"New due date (YYYY-MM-DD) [{task['due_date']}]: ").strip()
    if new_date:
        try:
            task["due_date"] = datetime.strptime(new_date, "%Y-%m-%d").strftime("%Y-%m-%d")
        except ValueError:
            print("Invalid date format; keeping previous due date.")

    new_status = input(f"New status (Pending/In Progress/Completed) [{task['status']}]: ").strip()
    if new_status:
        status_map = {s.lower(): s for s in STATUSES}
        if new_status.lower() in status_map:
            task["status"] = status_map[new_status.lower()]
            if task["status"] == "Completed":
                if not task.get("completed_date"):
                    task["completed_date"] = get_valid_date("Enter completion date (YYYY-MM-DD): ")
            else:
                task["completed_date"] = None
        else:
            print("Invalid status entered; keeping previous status.")

    save_tasks(tasks)
    print(f"Task #{task['id']} updated successfully!")


def delete_task(tasks):
    """Delete a task selected by its Task ID after user confirmation."""
    if not tasks:
        print("\nNo tasks available to delete.")
        return

    display_task_list(tasks)
    raw_id = input("\nEnter Task ID to delete: ").strip()
    try:
        task_id = int(raw_id)
    except ValueError:
        print("Invalid ID! Please enter a numeric Task ID.")
        return

    task = find_task_by_id(tasks, task_id)
    if task is None:
        print(f"Task with ID {task_id} not found.")
        return

    confirm = input(f"Are you sure you want to delete '{task['name']}'? (y/n): ").strip().lower()
    if confirm == "y":
        tasks.remove(task)
        save_tasks(tasks)
        print(f"Task #{task_id} deleted successfully!")
    else:
        print("Delete cancelled.")


def search_tasks(tasks):
    """Search tasks by keyword in name, description, or category."""
    if not tasks:
        print("\nNo tasks in record to search.")
        return

    keyword = input("\nEnter keyword to search (name, description, or category): ").strip().lower()
    if not keyword:
        print("Search keyword cannot be empty.")
        return

    matches = [
        task
        for task in tasks
        if keyword in task["name"].lower()
        or keyword in str(task.get("description", "")).lower()
        or keyword in task["category"].lower()
    ]
    display_task_list(matches)


def view_productivity_report(tasks):
    """Analyze tasks using Pandas and display a productivity summary report."""
    if not tasks:
        print("\nNo tasks found to generate a productivity report.")
        return

    df = pd.DataFrame(tasks)
    total = len(df)
    completed = int((df["status"] == "Completed").sum())
    pending = int((df["status"] == "Pending").sum())
    in_progress = int((df["status"] == "In Progress").sum())
    completion_rate = round((completed / total) * 100, 1) if total > 0 else 0.0

    print("\n========= PRODUCTIVITY REPORT =========")
    print(f"Total Tasks         : {total}")
    print(f"Completed Tasks     : {completed}")
    print(f"Pending Tasks       : {pending}")
    print(f"In Progress Tasks   : {in_progress}")
    print(f"Completion Rate     : {completion_rate}%")

    print("\nCategory-wise Tasks:")
    cat_counts = df["category"].value_counts()
    for cat, count in cat_counts.items():
        print(f"  {cat:<18}: {int(count)}")

    print("\nCompleted Tasks by Category:")
    comp_df = df[df["status"] == "Completed"]
    if not comp_df.empty:
        comp_cat_counts = comp_df["category"].value_counts()
        for cat, count in comp_cat_counts.items():
            print(f"  {cat:<18}: {int(count)}")
    else:
        print("  No completed tasks yet.")

    print("\nPriority Distribution:")
    for prio in PRIORITIES:
        count = int((df["priority"] == prio).sum())
        print(f"  {prio:<18}: {count}")

    # Check actual completion dates vs due dates for completed tasks
    dated_comp = comp_df[comp_df["completed_date"].notna() & (comp_df["completed_date"] != "")]
    if not dated_comp.empty:
        on_time = int((dated_comp["completed_date"] <= dated_comp["due_date"]).sum())
        print(f"\nCompleted On/Before Due Date: {on_time} of {len(dated_comp)}")

    print("========================================")


def generate_charts(tasks):
    """Generate and save four Matplotlib charts from the current task dataset."""
    if not tasks:
        print("\nNo tasks available to generate charts.")
        return

    df = pd.DataFrame(tasks)
    saved_files = []

    # Chart 1: Task Status Breakdown (Completed, In Progress, Pending)
    status_order = ["Completed", "In Progress", "Pending"]
    status_counts = [int((df["status"] == s).sum()) for s in status_order]
    non_zero_labels = [s for s, c in zip(status_order, status_counts) if c > 0]
    non_zero_values = [c for c in status_counts if c > 0]
    status_colors = {"Completed": "#2e8b57", "In Progress": "#f0ad4e", "Pending": "#d9534f"}
    pie_colors = [status_colors[s] for s in non_zero_labels]

    if non_zero_values:
        plt.figure(figsize=(6.5, 5.5))
        plt.pie(
            non_zero_values,
            labels=non_zero_labels,
            autopct="%1.1f%%",
            startangle=90,
            colors=pie_colors,
        )
        plt.title("Task Completion Status (Completed vs Pending & In Progress)")
        plt.tight_layout()
        plt.savefig("completed_vs_pending.png", dpi=150)
        plt.close()
        saved_files.append("completed_vs_pending.png")

    # Chart 2: Tasks by Category
    cat_counts = df["category"].value_counts()
    plt.figure(figsize=(7, 4.5))
    bars = plt.bar(cat_counts.index, cat_counts.values, color="#4a6fa5")
    plt.title("Tasks by Category")
    plt.xlabel("Category")
    plt.ylabel("Number of Tasks")
    plt.yticks(range(0, int(cat_counts.max()) + 2))
    for bar in bars:
        height = bar.get_height()
        plt.text(bar.get_x() + bar.get_width() / 2, height + 0.08, str(int(height)), ha="center")
    plt.tight_layout()
    plt.savefig("tasks_by_category.png", dpi=150)
    plt.close()
    saved_files.append("tasks_by_category.png")

    # Chart 3: Tasks by Priority
    prio_counts = [int((df["priority"] == p).sum()) for p in PRIORITIES]
    prio_colors = ["#d9534f", "#f0ad4e", "#5bc0de"]
    plt.figure(figsize=(7, 4.5))
    bars = plt.bar(PRIORITIES, prio_counts, color=prio_colors)
    plt.title("Tasks by Priority")
    plt.xlabel("Priority Level")
    plt.ylabel("Number of Tasks")
    plt.yticks(range(0, max(prio_counts) + 2))
    for bar in bars:
        height = bar.get_height()
        plt.text(bar.get_x() + bar.get_width() / 2, height + 0.08, str(int(height)), ha="center")
    plt.tight_layout()
    plt.savefig("tasks_by_priority.png", dpi=150)
    plt.close()
    saved_files.append("tasks_by_priority.png")

    # Chart 4: Task Completion Over Time
    completed_df = df[df["status"] == "Completed"].copy()
    completed_df = completed_df[
        completed_df["completed_date"].notna() & (completed_df["completed_date"] != "")
    ]

    plt.figure(figsize=(7, 4.5))
    if not completed_df.empty:
        daily_completed = completed_df.groupby("completed_date")["id"].count().sort_index()
        plt.plot(
            daily_completed.index,
            daily_completed.values,
            marker="o",
            linewidth=2,
            color="#2e8b57",
        )
        for x_val, y_val in zip(daily_completed.index, daily_completed.values):
            plt.text(x_val, y_val + 0.08, str(int(y_val)), ha="center")
        plt.yticks(range(0, int(daily_completed.max()) + 2))
        plt.xticks(rotation=25)
    else:
        plt.text(
            0.5,
            0.5,
            "No completed tasks with completion dates recorded yet.",
            ha="center",
            va="center",
            transform=plt.gca().transAxes,
            fontsize=11,
        )
        plt.xticks([])
        plt.yticks([])

    plt.title("Task Completion Over Time")
    plt.xlabel("Completion Date")
    plt.ylabel("Completed Tasks")
    plt.tight_layout()
    plt.savefig("completion_over_time.png", dpi=150)
    plt.close()
    saved_files.append("completion_over_time.png")

    print("Charts generated successfully:")
    for filename in saved_files:
        print(f"  - {filename}")


def show_menu():
    """Print the main application menu."""
    print("\n====================================")
    print("    PRODUCTIVITY MANAGEMENT SYSTEM")
    print("====================================")
    print("1. Add New Task")
    print("2. View All Tasks")
    print("3. Update Task")
    print("4. Delete Task")
    print("5. Search Task")
    print("6. View Productivity Report")
    print("7. Generate Charts")
    print("8. Exit")


def main():
    """Run the main interactive menu loop."""
    tasks = load_tasks()

    while True:
        show_menu()
        choice = input("Enter your choice (1-8): ").strip()

        if choice == "1":
            add_task(tasks)
        elif choice == "2":
            display_task_list(tasks)
        elif choice == "3":
            update_task(tasks)
        elif choice == "4":
            delete_task(tasks)
        elif choice == "5":
            search_tasks(tasks)
        elif choice == "6":
            view_productivity_report(tasks)
        elif choice == "7":
            generate_charts(tasks)
        elif choice == "8":
            save_tasks(tasks)
            print("Tasks saved. Exiting Productivity Management System. Goodbye!")
            break
        else:
            print("Invalid menu choice! Please enter a number from 1 to 8.")


if __name__ == "__main__":
    main()
