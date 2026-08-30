"""
todo_manager.py
CloudExify Python Internship — Month 2 Project 4 (FINAL PROJECT)
Project: To-Do List Manager
Author: CloudExify Intern
"""

import json
import os
from datetime import datetime

FILE = "tasks.json"
next_id = 1


def load_tasks(filepath=FILE):
    """Load tasks from JSON file and set next_id."""
    global next_id
    if not os.path.exists(filepath):
        return []
    try:
        with open(filepath, "r", encoding="utf-8") as f:
            tasks = json.load(f)
        if tasks:
            next_id = max(t["id"] for t in tasks) + 1
        return tasks
    except (json.JSONDecodeError, OSError):
        return []


def save_tasks(tasks, filepath=FILE):
    """Save tasks list to JSON file with indent 4."""
    with open(filepath, "w", encoding="utf-8") as f:
        json.dump(tasks, f, indent=4)


def add_task(tasks, filepath=FILE):
    """Add a new task with validation and auto-timestamp."""
    global next_id
    print("\n--- ADD NEW TASK ---")
    title = input("Task title: ").strip()
    if not title:
        print("Title cannot be empty!")
        return None

    # Priority selection
    print("Priority: 1) High  2) Medium  3) Low")
    while True:
        choice = input("Select (1-3): ").strip()
        if choice == "1":
            priority = "High"
            break
        elif choice == "2":
            priority = "Medium"
            break
        elif choice == "3":
            priority = "Low"
            break
        else:
            print("Enter 1, 2, or 3!")

    # Due date
    due_date = input("Due date (YYYY-MM-DD) or skip: ").strip()
    if due_date:
        try:
            # Validate format
            datetime.strptime(due_date, "%Y-%m-%d")
        except ValueError:
            print("Invalid date format! Setting to 'No due date'.")
            due_date = "No due date"
    else:
        due_date = "No due date"

    # Category (Bonus Feature)
    print("Category: 1) Work  2) Study  3) Personal  4) Other (or skip for General)")
    cat_choice = input("Select (1-4) or press Enter: ").strip()
    if cat_choice == "1":
        category = "Work"
    elif cat_choice == "2":
        category = "Study"
    elif cat_choice == "3":
        category = "Personal"
    elif cat_choice == "4":
        category = "Other"
    else:
        category = "General"

    task = {
        "id": next_id,
        "title": title,
        "priority": priority,
        "category": category,
        "due_date": due_date,
        "status": "Pending",
        "created": datetime.now().strftime("%Y-%m-%d %H:%M"),
    }
    tasks.append(task)
    next_id += 1
    save_tasks(tasks, filepath=filepath)
    print(f"Task added! ID: {task['id']}")
    return task


def view_tasks(tasks, filter_status=None, filter_priority=None, filter_category=None):
    """Display tasks in formatted table sorted by priority."""
    display = tasks
    if filter_status:
        display = [t for t in display if t.get("status") == filter_status]
    if filter_priority:
        display = [t for t in display if t.get("priority") == filter_priority]
    if filter_category:
        display = [t for t in display if t.get("category") == filter_category]

    if not display:
        print("\nNo tasks found!")
        return display

    # Sort: High priority first
    priority_order = {"High": 1, "Medium": 2, "Low": 3}
    display = sorted(
        display, key=lambda t: priority_order.get(t.get("priority", "Low"), 4)
    )

    print(
        f"\n{'ID':<5} {'Title':<25} {'Priority':<10} {'Category':<10} {'Status':<10} {'Due Date'}"
    )
    print("-" * 75)
    for t in display:
        status_mark = "DONE" if t.get("status") == "Done" else "..."
        cat = t.get("category", "General")
        print(
            f"{t['id']:<5} {t['title']:<25} {t['priority']:<10} {cat:<10} {status_mark:<10} {t.get('due_date', 'No due date')}"
        )
    return display


def mark_done(tasks, filepath=FILE):
    """Mark a pending task as done."""
    view_tasks(tasks, filter_status="Pending")
    try:
        task_id = int(input("\nEnter task ID to mark done: "))
    except ValueError:
        print("Please enter a number!")
        return False

    for task in tasks:
        if task["id"] == task_id:
            if task.get("status") == "Done":
                print("Task is already done!")
                return False
            else:
                task["status"] = "Done"
                save_tasks(tasks, filepath=filepath)
                print(f"Task '{task['title']}' marked as done!")
                return True
    print(f"No task found with ID {task_id}")
    return False


def delete_task(tasks, filepath=FILE):
    """Delete a task after user confirmation."""
    view_tasks(tasks)
    try:
        task_id = int(input("\nEnter task ID to delete: "))
    except ValueError:
        print("Please enter a number!")
        return False

    for i, task in enumerate(tasks):
        if task["id"] == task_id:
            confirm = input(f"Delete '{task['title']}'? (yes/no): ").lower().strip()
            if confirm in ["yes", "y"]:
                tasks.pop(i)
                save_tasks(tasks, filepath=filepath)
                print("Task deleted!")
                return True
            else:
                print("Deletion cancelled.")
                return False
    print(f"No task found with ID {task_id}")
    return False


def show_stats(tasks):
    """Display task completion statistics."""
    total = len(tasks)
    done = sum(1 for t in tasks if t.get("status") == "Done")
    pending = total - done
    high = sum(
        1
        for t in tasks
        if t.get("priority") == "High" and t.get("status") == "Pending"
    )

    print("\n=== TASK STATISTICS ===")
    print(f"Total Tasks   : {total}")
    print(f"Completed     : {done}")
    print(f"Pending       : {pending}")
    print(f"High Priority : {high} pending")
    if total > 0:
        pct = (done / total) * 100
        print(f"Completion    : {pct:.0f}%")
    return {
        "total": total,
        "done": done,
        "pending": pending,
        "high_priority_pending": high,
        "completion_rate": (done / total * 100) if total > 0 else 0,
    }


# ==========================================
# BONUS CHALLENGES
# ==========================================


def search_tasks(tasks):
    """Bonus: Search tasks by keyword in title."""
    keyword = input("\nEnter search keyword: ").strip().lower()
    if not keyword:
        print("Search keyword cannot be empty!")
        return
    matched = [t for t in tasks if keyword in t.get("title", "").lower()]
    if not matched:
        print(f"No tasks found matching '{keyword}'!")
        return
    print(f"\n--- Search Results for '{keyword}' ({len(matched)} found) ---")
    view_tasks(matched)


def show_overdue_tasks(tasks):
    """Bonus: Show overdue tasks (past due date & pending)."""
    today = datetime.now().date()
    overdue = []
    for t in tasks:
        if t.get("status") == "Pending" and t.get("due_date") not in [
            "No due date",
            None,
            "",
        ]:
            try:
                task_date = datetime.strptime(t["due_date"], "%Y-%m-%d").date()
                if task_date < today:
                    overdue.append(t)
            except ValueError:
                continue

    print("\n=== OVERDUE TASKS ===")
    if not overdue:
        print("No overdue tasks! You are on track.")
    else:
        view_tasks(overdue)


def show_due_today(tasks):
    """Bonus: Show tasks due today."""
    today_str = datetime.now().strftime("%Y-%m-%d")
    due_today = [
        t
        for t in tasks
        if t.get("status") == "Pending" and t.get("due_date") == today_str
    ]

    print(f"\n=== TASKS DUE TODAY ({today_str}) ===")
    if not due_today:
        print("No tasks due today!")
    else:
        view_tasks(due_today)


def edit_task(tasks, filepath=FILE):
    """Bonus: Edit task title, priority, due date, or category."""
    view_tasks(tasks)
    try:
        task_id = int(input("\nEnter task ID to edit: "))
    except ValueError:
        print("Please enter a number!")
        return False

    task = next((t for t in tasks if t["id"] == task_id), None)
    if not task:
        print(f"No task found with ID {task_id}")
        return False

    print(f"\n--- Editing Task #{task['id']}: {task['title']} ---")
    new_title = input(f"New title (leave empty to keep '{task['title']}'): ").strip()
    if new_title:
        task["title"] = new_title

    print("New Priority: 1) High  2) Medium  3) Low  4) Keep current")
    p_choice = input(f"Select (1-4, current: {task['priority']}): ").strip()
    if p_choice == "1":
        task["priority"] = "High"
    elif p_choice == "2":
        task["priority"] = "Medium"
    elif p_choice == "3":
        task["priority"] = "Low"

    new_due = input(
        f"New due date (YYYY-MM-DD or skip to keep '{task.get('due_date')}'): "
    ).strip()
    if new_due:
        try:
            datetime.strptime(new_due, "%Y-%m-%d")
            task["due_date"] = new_due
        except ValueError:
            print("Invalid date format, keeping previous due date.")

    print("New Category: 1) Work  2) Study  3) Personal  4) Other  5) Keep current")
    c_choice = input(
        f"Select (1-5, current: {task.get('category', 'General')}): "
    ).strip()
    if c_choice == "1":
        task["category"] = "Work"
    elif c_choice == "2":
        task["category"] = "Study"
    elif c_choice == "3":
        task["category"] = "Personal"
    elif c_choice == "4":
        task["category"] = "Other"

    save_tasks(tasks, filepath=filepath)
    print("Task updated successfully!")
    return True


def filter_by_category_menu(tasks):
    """Bonus: Filter tasks by category."""
    print("\nSelect Category to View:")
    print("1. Work")
    print("2. Study")
    print("3. Personal")
    print("4. Other")
    print("5. General")
    c = input("Choose (1-5): ").strip()
    cat_map = {
        "1": "Work",
        "2": "Study",
        "3": "Personal",
        "4": "Other",
        "5": "General",
    }
    category = cat_map.get(c)
    if category:
        view_tasks(tasks, filter_category=category)
    else:
        print("Invalid category choice!")


def bonus_menu(tasks, filepath=FILE):
    """Sub-menu for bonus features."""
    while True:
        print("\n=== BONUS FEATURES ===")
        print("1. Search tasks by keyword")
        print("2. Show overdue tasks")
        print("3. Show tasks due today")
        print("4. Edit task")
        print("5. Filter tasks by category")
        print("6. Back to main menu")

        choice = input("Choose (1-6): ").strip()
        if choice == "1":
            search_tasks(tasks)
        elif choice == "2":
            show_overdue_tasks(tasks)
        elif choice == "3":
            show_due_today(tasks)
        elif choice == "4":
            edit_task(tasks, filepath=filepath)
        elif choice == "5":
            filter_by_category_menu(tasks)
        elif choice == "6":
            break
        else:
            print("Invalid choice! Enter 1-6.")


def main():
    """Main application loop."""
    tasks = load_tasks()
    print("========================================")
    print(" CloudExify To-Do List Manager v2.0    ")
    print("========================================")
    print(f"Loaded {len(tasks)} tasks.")

    while True:
        print("\n=== TO-DO LIST MANAGER ===")
        print("1. Add task")
        print("2. View all tasks")
        print("3. View pending tasks")
        print("4. View high priority")
        print("5. Mark task as done")
        print("6. Delete task")
        print("7. Show statistics")
        print("8. Bonus features (Search, Overdue, Edit, Categories)")
        print("9. Exit")

        choice = input("Choose (1-9): ").strip()

        if choice == "1":
            add_task(tasks)
        elif choice == "2":
            view_tasks(tasks)
        elif choice == "3":
            view_tasks(tasks, filter_status="Pending")
        elif choice == "4":
            view_tasks(tasks, filter_priority="High")
        elif choice == "5":
            mark_done(tasks)
        elif choice == "6":
            delete_task(tasks)
        elif choice == "7":
            show_stats(tasks)
        elif choice == "8":
            bonus_menu(tasks)
        elif choice == "9" or choice == "exit":
            print("Goodbye!")
            break
        else:
            print("Invalid choice!")


if __name__ == "__main__":
    main()
