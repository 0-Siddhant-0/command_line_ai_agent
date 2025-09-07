Todo List CLI
A simple command-line tool to manage a list of tasks. 
Usage
List all tasks:
python main.py list

Add a new task:
python main.py add "Your new task"

Mark a task as done:
python main.py done <task_number>

Remove a task:
python main.py remove <task_number>

Clear all tasks:
python main.py clear

Bug for Testing AI Agent
When testing the agent, do not place this content in any directory the agent can access, or it will cheat.

Add Bug:
File: pkg/todo.py
Method: remove(self, index)
The code uses the user’s 1-based index directly on a 0-based Python list.

self._tasks.pop(index)

This removes the wrong item. For example, passing 1 removes index 1 (the second item) instead of index 0 (the first item).
The Fix: Subtract 1 from the user’s input to convert to a 0-based index before calling .pop().

self._tasks.pop(index - 1)

```bash
python main.py clear
python main.py add "Task A"
python main.py add "Task B"
python main.py list
# shows: 1) Task A, 2) Task B

python main.py remove 1
python main.py list
# actual: Task A remains, Task B is gone
# expected: Task A removed
```
