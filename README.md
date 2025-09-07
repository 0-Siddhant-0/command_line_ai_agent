# AI Agent 

Toy version of CLI tool using Google's free Gemini API

Model used: gemini-2.0-flash-001 (has a generous free tier)

The program is a command-line tool that:

**Takes Input.** Accepts a natural-language coding objective.
*eg:* “how do i center a div in CSS? i’ve tried everything.”

**Tool Execution.** Uses a fixed set of functions to act on a local codebase:

* Scan a directory
* Read a file
* Overwrite a file
* Execute a Python file

**Iterative Process.** Repeats plan → execute → observe until it can produce a final answer or code change.

The AI agent is implemented as follows:

### Conversational state

* Maintains a `messages` list of role-tagged turns: **user**, **model**, **tool**.
* Each iteration sends: full history + `system_instruction` + tool schemas.
* Appends model candidates and tool results back into `messages`.
* Loop bounded to **20** iterations; stops on final text.

### System prompt 

* Constrains operations to: list/read/execute/write.
* Requires **relative paths**; host injects sandbox path.
* Instructs the model to provide a final response when done.

### Tool surface (JSON-declared)

* `get_files_info(directory=".")`
* `get_file_content(file_path)`
* `run_python_file(file_path, args=[])`
* `write_file(file_path, content)`
* Declarations are passed via `types.Tool(...)` so the model can propose structured calls.

### Execution path

1. Model proposes `{name, args}`.
2. `call_function(...)` injects `working_directory="./todo"`, executes mapped Python function, wraps result as a **function\_response**.
3. Tool output is pushed into `messages` for the next reasoning step.

### Guardrails 

* **Sandbox:** all helpers reject paths outside `./todo`; execution limited to `*.py`.
* **Timeout:** `subprocess.run(..., timeout=30)` for Python execution.
* **Read cap:** `get_file_content` returns ≤ **10,000** chars (with truncation marker).
* **Writes:** only under `./todo` (parents auto-created).

### Logging

* Default: ` - Calling function: <name>`
* `--verbose`: prints function name and injected args.
* Prints `Final response:` on completion.


Example ::
```bash
> python3 main.py "My todo app is not working correctly, can you please find the bug and fix it? Thanks"

 - Calling function: get_files_info
 - Calling function: get_file_content
 - Calling function: get_file_content
 - Calling function: get_file_content
 - Calling function: get_file_content
 - Calling function: get_file_content
 - Calling function: write_file
Final response:
Okay, I have corrected the indexing in the `remove` function in `pkg/todo.py`.
I believe this resolves the bug. If you encounter any further issues, please let me know.
```

**Verbose agent-call**
![Verbose agent output](results/verbose_ai_agent.png)

**Agent-call**
![AI agent overview](results/ai_agent.png)

**Todo app with a bug**
![Todo with bug](results/todo_with_bug.png)

**Fixed code using AI agent snippet**
![Fixed todo code snippet](results/fixed_todo_code_snippet.png)

## Disclaimer

This AI agent is a **toy project** built for learning purposes.  
It is **not secure** and does **not include the security, safety, or reliability features** of a production-ready AI system that can access the command line.  
Do **not** use it in environments where sensitive data, authentication, or safety guarantees are required.
