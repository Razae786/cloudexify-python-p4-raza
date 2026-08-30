# CloudExify Summer Internship 2026
## Python Programming — Month 2 | Project 4 (FINAL PROJECT)
### **To-Do List Manager (CLI & Web Dashboard)**

---

## 📌 Student Details
- **Student Name:** *[Your Name]*
- **Registration Number:** *[CX-2026-XXXX]*
- **Project Submission:** Month 2 — Final Project (Project 4)
- **Repository Name:** `cloudexify-python-p4-yourname`

---

## 🚀 Overview
The **To-Do List Manager** is the capstone project for Month 2 of the CloudExify Python Internship. It provides a robust, persistent command-line task manager and modern web dashboard built with Python 3.x, `json`, `datetime`, and `os` modules. 

The application enables users to manage daily tasks, track deadlines, monitor real-time completion analytics, and organize items across customizable categories and priorities.

---

## 📋 Features

### 🌟 Core Requirements
1. **JSON Data Persistence:** Automatically loads and stores tasks in structured `tasks.json` with auto-incrementing ID assignment.
2. **Add Tasks:** Validate non-empty title, select priority level (`High`, `Medium`, `Low`), record due date, and auto-stamp creation timestamp (`YYYY-MM-DD HH:MM`).
3. **Formatted Table Display:** Tabular task view sorted by priority hierarchy (`High` &rarr; `Medium` &rarr; `Low`).
4. **Task Filtering:** Instant views for all tasks, pending tasks only, and high-priority items.
5. **Mark Done:** Select tasks by ID with validation against already-completed tasks.
6. **Task Deletion:** Safe deletion with confirmation prompt (`yes`/`no`).
7. **Real-time Statistics:** Calculates total tasks, completed, pending, high-priority pending items, and overall completion percentage (`%`).

### 💎 Bonus Challenges Completed (All 5 Implemented!)
1. **Overdue Task Detection:** Automatically detects pending tasks whose due dates have passed today's date.
2. **Due Today Filter:** Highlights tasks due on the current day.
3. **Search by Keyword:** Case-insensitive search across task titles.
4. **Edit Task:** Modify task title, priority, due date, or category on the fly.
5. **Task Categories:** Multi-category organization (`Work`, `Study`, `Personal`, `Other`, `General`).
6. **Interactive Web Dashboard:** Premium modern UI (`web/index.html`) with real-time statistics cards, live filtering, and import/export `tasks.json` support.

---

## 📁 Project Structure

```plaintext
Project 4/
├── todo_manager.py        # Main Python CLI source file
├── test_todo_manager.py   # Automated test suite (100% test checklist coverage)
├── tasks.json             # Structured JSON task database
├── web/
│   └── index.html         # Modern interactive Web UI Dashboard
└── README.md              # Submission documentation & verification checklist
```

---

## 💻 How to Run

### 1. Run the Python CLI Tool
Make sure you have Python 3.8+ installed:
```bash
python todo_manager.py
```

### 2. Run Automated Unit Tests
Run the test suite verifying all 10 core checklist cases plus bonus features:
```bash
python -m unittest test_todo_manager.py -v
```

### 3. Open the Web Dashboard
Open `web/index.html` in any modern web browser or start a lightweight server:
```bash
python -m http.server 8000
```
Then navigate to `http://localhost:8000/web/` in your browser.

---

## 📸 Execution Demos & CLI Outputs

### 1. Main Menu & Tabular Task View
```text
========================================
 CloudExify To-Do List Manager v2.0    
========================================
Loaded 5 tasks.

=== TO-DO LIST MANAGER ===
1. Add task
2. View all tasks
3. View pending tasks
4. View high priority
5. Mark task as done
6. Delete task
7. Show statistics
8. Bonus features (Search, Overdue, Edit, Categories)
9. Exit
Choose (1-9): 2

ID    Title                     Priority   Category   Status     Due Date
---------------------------------------------------------------------------
1     Complete Python Project 4 High       Study      ...        2026-08-30
2     Prepare GitHub Submission High       Study      ...        2026-08-31
5     Submit Internship Docs    High       Work       ...        2026-09-05
3     Review Month 1 Tracker    Medium     Study      DONE       2026-08-25
4     Grocery Shopping          Low        Personal   ...        2026-09-02
```

### 2. Statistics Calculation
```text
=== TASK STATISTICS ===
Total Tasks   : 5
Completed     : 1
Pending       : 4
High Priority : 3 pending
Completion    : 20%
```

---

## ✅ Testing Checklist Verification

| Test Case | Expected Result | Status |
| :--- | :--- | :---: |
| Add task with all fields | Task saved to JSON file | ✅ Passed |
| Add task with empty title | Error message shown, rejected | ✅ Passed |
| View all tasks | Shows sorted by priority (High first) | ✅ Passed |
| View pending only | No done tasks shown | ✅ Passed |
| Mark task as done | Status changes to Done, saved | ✅ Passed |
| Mark already-done task | Message: already done | ✅ Passed |
| Delete task with confirmation | Task removed | ✅ Passed |
| Delete task — say no | Task kept | ✅ Passed |
| Statistics show correct counts | Math is 100% accurate | ✅ Passed |
| Restart app | Tasks still there, JSON reloaded | ✅ Passed |
| Bonus: Overdue & Due Today | Accurate date comparisons | ✅ Passed |
| Bonus: Keyword Search & Categories | Filtered results accurately | ✅ Passed |

---

## 🔗 CloudExify Internship Portfolio (All 4 Projects)

| Month | Project | Description | GitHub Repository Link |
| :--- | :--- | :--- | :--- |
| **Month 1** | **Project 1: Expense Tracker** | Personal finance CLI tool with category breakdowns | `https://github.com/yourusername/cloudexify-python-p1-expense-tracker` |
| **Month 1** | **Project 2: Grade Management System** | Student grading calculation & report generator | `https://github.com/yourusername/cloudexify-python-p2-grade-manager` |
| **Month 2** | **Project 3: Quiz Game** | Timed interactive Python quiz application | `https://github.com/yourusername/cloudexify-python-p3-quiz-game` |
| **Month 2** | **Project 4: To-Do List Manager** | Capstone task management CLI + Modern Web Dashboard | `https://github.com/yourusername/cloudexify-python-p4-todo-manager` |

---

## 📲 Submission Template
WhatsApp PM Format:
```text
[CX-2026-XXXX] Project 4 Done — https://github.com/yourusername/cloudexify-python-p4-todo-manager
```
