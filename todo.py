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


def add_todo(descriptions):
    todos = load_todos()
    for description in descriptions:
        todo = {
            "id": len(todos) + 1,
            "description": description,
            "done": False,
            "created": datetime.now().isoformat(),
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
        print(f"{t['id']}. {status} {t['description']}")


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
            }
            todos.append(new_todo)
            save_todos(todos)
            print(f"Duplicated: {t['description']}")
            return
    print(f"Todo {todo_id} not found")


def main():
    import sys

    if len(sys.argv) < 2:
        print("Usage: python todo.py <add|list|complete|delete|empty|duplicate> [args]")
        return

    cmd = sys.argv[1]
    if cmd == "add" and len(sys.argv) > 2:
        add_todo(sys.argv[2:])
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
    else:
        print("Invalid command")


if __name__ == "__main__":
    main()
