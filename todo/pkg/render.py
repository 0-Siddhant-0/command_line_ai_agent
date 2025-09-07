def render(tasks):
    if not tasks:
        return "┌──────────────┐\n│ No tasks yet │\n└──────────────┘"

    max_len = max(len(task["text"]) for task in tasks)
    box_width = max_len + 8

    box = []
    box.append("┌" + "─" * box_width + "┐")

    for i, task in enumerate(tasks):
        status = "[x]" if task["done"] else "[ ]"
        line = f"{i + 1}. {status} {task['text']}"
        padding = " " * (box_width - len(line) - 1)
        box.append(f"│ {line}{padding}│")

    box.append("└" + "─" * box_width + "┘")
    return "\n".join(box)

