"""The plan. Lives Here, not in the transcript, and is re-injected every turn. This is the agent's memory of what it is trying to do."""

MARKS = {"pending": "⏳", "done": "✅", "failed": "❌", "in_progress": "🔄"}

TODOS = []

def write_todos(todos):
    """Replace the whole list. Exactly one task may be in_progress."""
    active = [t for t in todos if t["status"] == "in_progress"]
    if len(active) > 1:
        raise ValueError("Only one task can be in progress at a time.")
    global TODOS
    TODOS = todos
    return todos_prompt()

def todos_prompt():
    """Return a string representation of the todos."""
    if not TODOS:
        return "No tasks."
    lines = []
    for i, todo in enumerate(TODOS):
        mark = MARKS.get(todo["status"], "")
        lines.append(f"{i+1}. {mark} {todo['task']}")
    return "\n".join(lines)

def active_form():
    """Return the active task in a form suitable for the LLM to edit."""
    active = [t for t in TODOS if t["status"] == "in_progress"]
    if not active:
        return None
    task = active[0]
    return {
        "task": task["task"],
        "status": task["status"]
    }