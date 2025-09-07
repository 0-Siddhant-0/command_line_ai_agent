import sys
from pkg.todo import TodoList
from pkg.render import render

def main():
    todo_list = TodoList()

    if len(sys.argv) < 2:
        print("Todo List App")
        print('Usage: python main.py <command> [arguments]')
        print('Commands: list, add, done, remove, clear')
        return

    command = sys.argv[1]
    args = sys.argv[2:]

    try:
        if command == "add" and args:
            task = " ".join(args)
            todo_list.add(task)
            print(f"Added task: '{task}'")
        elif command == "list":
            tasks = todo_list.get_tasks()
            print(render(tasks))
        elif command == "done" and args:
            index = int(args[0])
            todo_list.mark_done(index)
            print(f"Marked task {index} as done.")
        elif command == "remove" and args:
            index = int(args[0])
            todo_list.remove(index)
            print(f"Removed task {index}.")
        elif command == "clear":
            todo_list.clear()
            print("All tasks cleared.")
        else:
            print(f"Unknown command: {command}")
    except Exception as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    main()
