import json
import os

class TodoList:
    def __init__(self, filename="tasks.json"):
        self.filename = filename
        self._tasks = self._load_tasks()

    def _load_tasks(self):
        if not os.path.exists(self.filename):
            return []
        try:
            with open(self.filename, "r") as f:
                return json.load(f)
        except (json.JSONDecodeError, FileNotFoundError):
            return []

    def _save_tasks(self):
        with open(self.filename, "w") as f:
            json.dump(self._tasks, f, indent=4)

    def add(self, text):
        self._tasks.append({"text": text, "done": False})
        self._save_tasks()

    def mark_done(self, index):
        if 0 < index <= len(self._tasks):
            self._tasks[index - 1]["done"] = True
            self._save_tasks()
        else:
            raise IndexError("Task index out of range.")

    def remove(self, index):
        if 0 < index <= len(self._tasks):
            self._tasks.pop(index - 1)
            self._save_tasks()
        else:
            raise IndexError("Task index out of range.")

    def get_tasks(self):
        return self._tasks

    def clear(self):
        self._tasks = []
        self._save_tasks()
