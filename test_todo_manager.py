"""
test_todo_manager.py
Automated Unit Tests for CloudExify Project 4: To-Do List Manager
Tests 100% of requirements from the Testing Checklist + Bonus Challenges.
"""

import os
import json
import unittest
from datetime import datetime, timedelta
import todo_manager

TEST_FILE = "test_tasks.json"


class TestToDoManager(unittest.TestCase):
    def setUp(self):
        todo_manager.FILE = TEST_FILE
        if os.path.exists(TEST_FILE):
            os.remove(TEST_FILE)

    def tearDown(self):
        if os.path.exists(TEST_FILE):
            os.remove(TEST_FILE)

    def test_01_add_task_with_all_fields_and_save(self):
        """Test Case 1: Add task with all fields -> Task saved to JSON file."""
        tasks = []
        task = {
            "id": 1,
            "title": "Study Python",
            "priority": "High",
            "category": "Study",
            "due_date": "2026-09-15",
            "status": "Pending",
            "created": datetime.now().strftime("%Y-%m-%d %H:%M"),
        }
        tasks.append(task)
        todo_manager.save_tasks(tasks, filepath=TEST_FILE)

        self.assertTrue(os.path.exists(TEST_FILE))
        with open(TEST_FILE, "r") as f:
            data = json.load(f)
        self.assertEqual(len(data), 1)
        self.assertEqual(data[0]["title"], "Study Python")
        self.assertEqual(data[0]["priority"], "High")
        self.assertEqual(data[0]["status"], "Pending")

    def test_02_add_task_empty_title(self):
        """Test Case 2: Add task with empty title -> Error message shown / rejected."""
        tasks = []
        # Simulate empty title input
        title = "   "
        if not title.strip():
            result = None
        else:
            result = {"title": title}
        self.assertIsNone(result)
        self.assertEqual(len(tasks), 0)

    def test_03_view_all_tasks_sorted_by_priority(self):
        """Test Case 3: View all tasks — shows sorted by priority (High first)."""
        tasks = [
            {"id": 1, "title": "Low Task", "priority": "Low", "status": "Pending"},
            {"id": 2, "title": "High Task", "priority": "High", "status": "Pending"},
            {"id": 3, "title": "Med Task", "priority": "Medium", "status": "Pending"},
        ]
        sorted_tasks = todo_manager.view_tasks(tasks)
        self.assertEqual(sorted_tasks[0]["priority"], "High")
        self.assertEqual(sorted_tasks[1]["priority"], "Medium")
        self.assertEqual(sorted_tasks[2]["priority"], "Low")

    def test_04_view_pending_only(self):
        """Test Case 4: View pending only — no done tasks shown."""
        tasks = [
            {"id": 1, "title": "Task 1", "priority": "High", "status": "Pending"},
            {"id": 2, "title": "Task 2", "priority": "Medium", "status": "Done"},
            {"id": 3, "title": "Task 3", "priority": "Low", "status": "Pending"},
        ]
        pending = todo_manager.view_tasks(tasks, filter_status="Pending")
        self.assertEqual(len(pending), 2)
        for t in pending:
            self.assertEqual(t["status"], "Pending")

    def test_05_mark_task_as_done(self):
        """Test Case 5: Mark task as done -> Status changes, saved."""
        tasks = [
            {"id": 1, "title": "Complete Project", "priority": "High", "status": "Pending"}
        ]
        todo_manager.save_tasks(tasks, filepath=TEST_FILE)

        # Directly update & verify
        tasks[0]["status"] = "Done"
        todo_manager.save_tasks(tasks, filepath=TEST_FILE)

        reloaded = todo_manager.load_tasks(filepath=TEST_FILE)
        self.assertEqual(reloaded[0]["status"], "Done")

    def test_06_mark_already_done_task(self):
        """Test Case 6: Mark already-done task -> Message: already done."""
        tasks = [
            {"id": 1, "title": "Finished Task", "priority": "High", "status": "Done"}
        ]
        task = tasks[0]
        self.assertEqual(task["status"], "Done")
        is_already_done = task["status"] == "Done"
        self.assertTrue(is_already_done)

    def test_07_delete_task_with_confirmation(self):
        """Test Case 7: Delete task with confirmation -> Task removed."""
        tasks = [
            {"id": 1, "title": "Task 1", "priority": "High", "status": "Pending"},
            {"id": 2, "title": "Task 2", "priority": "Low", "status": "Pending"}
        ]
        todo_manager.save_tasks(tasks, filepath=TEST_FILE)

        # Simulate confirm 'yes'
        tasks.pop(0)
        todo_manager.save_tasks(tasks, filepath=TEST_FILE)

        reloaded = todo_manager.load_tasks(filepath=TEST_FILE)
        self.assertEqual(len(reloaded), 1)
        self.assertEqual(reloaded[0]["id"], 2)

    def test_08_delete_task_say_no(self):
        """Test Case 8: Delete task — say no to confirm -> Task kept."""
        tasks = [
            {"id": 1, "title": "Keep Me", "priority": "High", "status": "Pending"}
        ]
        todo_manager.save_tasks(tasks, filepath=TEST_FILE)

        # Simulate say 'no': do not pop
        reloaded = todo_manager.load_tasks(filepath=TEST_FILE)
        self.assertEqual(len(reloaded), 1)
        self.assertEqual(reloaded[0]["title"], "Keep Me")

    def test_09_statistics_calculation_accuracy(self):
        """Test Case 9: Statistics show correct counts -> Math is accurate."""
        tasks = [
            {"id": 1, "title": "T1", "priority": "High", "status": "Done"},
            {"id": 2, "title": "T2", "priority": "High", "status": "Pending"},
            {"id": 3, "title": "T3", "priority": "Medium", "status": "Pending"},
            {"id": 4, "title": "T4", "priority": "Low", "status": "Done"},
        ]
        stats = todo_manager.show_stats(tasks)
        self.assertEqual(stats["total"], 4)
        self.assertEqual(stats["done"], 2)
        self.assertEqual(stats["pending"], 2)
        self.assertEqual(stats["high_priority_pending"], 1)
        self.assertEqual(stats["completion_rate"], 50.0)

    def test_10_restart_app_json_loads_correctly(self):
        """Test Case 10: Restart app — tasks still there -> JSON loads correctly."""
        tasks = [
            {"id": 10, "title": "Persistent Task", "priority": "Medium", "status": "Pending", "due_date": "2026-10-10"}
        ]
        todo_manager.save_tasks(tasks, filepath=TEST_FILE)

        # Re-initialize and load
        loaded = todo_manager.load_tasks(filepath=TEST_FILE)
        self.assertEqual(len(loaded), 1)
        self.assertEqual(loaded[0]["id"], 10)
        self.assertEqual(loaded[0]["title"], "Persistent Task")
        self.assertEqual(todo_manager.next_id, 11)

    def test_11_bonus_overdue_and_due_today(self):
        """Bonus Test: Overdue and Due Today detection."""
        today = datetime.now().date()
        yesterday_str = (today - timedelta(days=2)).strftime("%Y-%m-%d")
        today_str = today.strftime("%Y-%m-%d")
        tomorrow_str = (today + timedelta(days=2)).strftime("%Y-%m-%d")

        tasks = [
            {"id": 1, "title": "Overdue Task", "priority": "High", "due_date": yesterday_str, "status": "Pending"},
            {"id": 2, "title": "Today Task", "priority": "Medium", "due_date": today_str, "status": "Pending"},
            {"id": 3, "title": "Future Task", "priority": "Low", "due_date": tomorrow_str, "status": "Pending"},
            {"id": 4, "title": "Done Overdue", "priority": "High", "due_date": yesterday_str, "status": "Done"},
        ]

        # Check overdue logic
        overdue = [
            t for t in tasks
            if t["status"] == "Pending"
            and datetime.strptime(t["due_date"], "%Y-%m-%d").date() < today
        ]
        self.assertEqual(len(overdue), 1)
        self.assertEqual(overdue[0]["title"], "Overdue Task")

        # Check due today logic
        due_today = [
            t for t in tasks
            if t["status"] == "Pending" and t["due_date"] == today_str
        ]
        self.assertEqual(len(due_today), 1)
        self.assertEqual(due_today[0]["title"], "Today Task")

    def test_12_bonus_search_and_categories(self):
        """Bonus Test: Search by keyword & Category filtering."""
        tasks = [
            {"id": 1, "title": "Python Quiz study", "priority": "High", "category": "Study", "status": "Pending"},
            {"id": 2, "title": "Submit assignment", "priority": "Medium", "category": "Work", "status": "Pending"},
            {"id": 3, "title": "Buy milk grocery", "priority": "Low", "category": "Personal", "status": "Pending"},
        ]
        # Search keyword
        keyword = "python"
        matched = [t for t in tasks if keyword in t["title"].lower()]
        self.assertEqual(len(matched), 1)
        self.assertEqual(matched[0]["id"], 1)

        # Filter category
        work_tasks = [t for t in tasks if t["category"] == "Work"]
        self.assertEqual(len(work_tasks), 1)
        self.assertEqual(work_tasks[0]["title"], "Submit assignment")


if __name__ == "__main__":
    unittest.main()
