import unittest
import os
from pkg.todo import TodoList

class TestTodoList(unittest.TestCase):
    def setUp(self):
        self.test_filename = "test_tasks.json"
        self.todo_list = TodoList(filename=self.test_filename)
        self.todo_list.clear()

    def tearDown(self):
        if os.path.exists(self.test_filename):
            os.remove(self.test_filename)

    def test_add_task(self):
        self.todo_list.add("Task 1")
        tasks = self.todo_list.get_tasks()
        self.assertEqual(len(tasks), 1)
        self.assertEqual(tasks[0]["text"], "Task 1")
        self.assertFalse(tasks[0]["done"])

    def test_mark_task_done(self):
        self.todo_list.add("Task 1")
        self.todo_list.mark_done(1)
        tasks = self.todo_list.get_tasks()
        self.assertTrue(tasks[0]["done"])

    def test_mark_invalid_task_done(self):
        with self.assertRaises(IndexError):
            self.todo_list.mark_done(1)

    def test_remove_first_task(self):
        self.todo_list.add("Task A")
        self.todo_list.add("Task B")
        self.todo_list.remove(1)
        tasks = self.todo_list.get_tasks()
        self.assertEqual(len(tasks), 1)
        self.assertEqual(tasks[0]["text"], "Task B")

    def test_remove_last_task(self):
        self.todo_list.add("Task A")
        self.todo_list.add("Task B")
        self.todo_list.remove(2)
        tasks = self.todo_list.get_tasks()
        self.assertEqual(len(tasks), 1)
        self.assertEqual(tasks[0]["text"], "Task A")

    def test_clear_tasks(self):
        self.todo_list.add("Task 1")
        self.todo_list.add("Task 2")
        self.todo_list.clear()
        tasks = self.todo_list.get_tasks()
        self.assertEqual(len(tasks), 0)

    def test_get_tasks_empty(self):
        tasks = self.todo_list.get_tasks()
        self.assertEqual(len(tasks), 0)


if __name__ == "__main__":
    unittest.main()

