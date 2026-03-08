import json
import os
from datetime import datetime

TODO_FILE = "todos.json"


def load_todos():
    if not os.path.exists(TODO_FILE):
        return []
    with open(TODO_FILE, "r") as f:
        return json.load(f)


def save_todos(todos):
    with open(TODO_FILE, "w") as f:
        json.dump(todos, f, indent=2)


def add_todo(descriptions, due=None):
    todos = load_todos()
    for description in descriptions:
        todo = {
            "id": len(todos) + 1,
            "description": description,
            "done": False,
            "created": datetime.now().isoformat(),
            "due": due,
        }
        todos.append(todo)
        print(f"Added: {description}")
    save_todos(todos)


def list_todos():
    todos = load_todos()
    if not todos:
        print("No todos yet.")
        return
    for t in todos:
        status = "[x]" if t["done"] else "[ ]"
        due_info = f" (due: {t['due']})" if t.get("due") else ""
        print(f"{t['id']}. {status} {t['description']}{due_info}")


def complete_todo(todo_id):
    todos = load_todos()
    for t in todos:
        if t["id"] == todo_id:
            t["done"] = True
            save_todos(todos)
            print(f"Completed: {t['description']}")
            return
    print(f"Todo {todo_id} not found")


def delete_todo(todo_id):
    todos = load_todos()
    todos = [t for t in todos if t["id"] != todo_id]
    save_todos(todos)
    print(f"Deleted todo {todo_id}")


def empty_todos():
    save_todos([])
    print("All todos cleared")


def duplicate_todo(todo_id):
    todos = load_todos()
    for t in todos:
        if t["id"] == todo_id:
            new_todo = {
                "id": len(todos) + 1,
                "description": t["description"],
                "done": False,
                "created": datetime.now().isoformat(),
                "due": t.get("due"),
            }
            todos.append(new_todo)
            save_todos(todos)
            print(f"Duplicated: {t['description']}")
            return
    print(f"Todo {todo_id} not found")


def upcoming():
    todos = load_todos()
    now = datetime.now()
    pending = [t for t in todos if not t["done"] and t.get("due")]
    if not pending:
        print("No upcoming todos with due dates.")
        return
    sorted_todos = sorted(pending, key=lambda t: datetime.fromisoformat(t["due"]))
    for t in sorted_todos:
        due_dt = datetime.fromisoformat(t["due"])
        diff = due_dt - now
        print(f"{t['id']}. {t['description']} (due: {t['due']})")


def main():
    import sys

    if len(sys.argv) < 2:
        print(
            "Usage: python todo.py <add|list|complete|delete|empty|duplicate|upcoming> [args]"
        )
        return

    cmd = sys.argv[1]
    if cmd == "add" and len(sys.argv) > 2:
        due = None
        if "--due" in sys.argv:
            idx = sys.argv.index("--due")
            if idx + 1 < len(sys.argv):
                due = sys.argv[idx + 1]
                sys.argv = sys.argv[:idx] + sys.argv[idx + 2 :]
        add_todo(sys.argv[2:], due)
    elif cmd == "list":
        list_todos()
    elif cmd == "complete" and len(sys.argv) > 2:
        complete_todo(int(sys.argv[2]))
    elif cmd == "delete" and len(sys.argv) > 2:
        delete_todo(int(sys.argv[2]))
    elif cmd == "empty":
        empty_todos()
    elif cmd == "duplicate" and len(sys.argv) > 2:
        duplicate_todo(int(sys.argv[2]))
    elif cmd == "upcoming":
        upcoming()
    else:
        print("Invalid command")


if __name__ == "__main__":
    main()
