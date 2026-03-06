import os
import json
import tempfile
import pytest

import todo


@pytest.fixture
def temp_todo_file(monkeypatch):
    with tempfile.NamedTemporaryFile(mode="w", suffix=".json", delete=False) as f:
        json.dump([], f)
        temp_path = f.name
    monkeypatch.setattr(todo, "TODO_FILE", temp_path)
    yield temp_path
    if os.path.exists(temp_path):
        os.remove(temp_path)


def test_load_todos_empty(temp_todo_file):
    todos = todo.load_todos()
    assert todos == []


def test_save_and_load_todos(temp_todo_file):
    todos = [{"id": 1, "description": "Test", "done": False}]
    todo.save_todos(todos)
    loaded = todo.load_todos()
    assert loaded == todos


def test_add_single_todo(temp_todo_file):
    todo.add_todo(["Buy milk"])
    todos = todo.load_todos()
    assert len(todos) == 1
    assert todos[0]["description"] == "Buy milk"
    assert todos[0]["done"] is False


def test_add_multiple_todos(temp_todo_file):
    todo.add_todo(["Task 1", "Task 2", "Task 3"])
    todos = todo.load_todos()
    assert len(todos) == 3
    assert todos[0]["description"] == "Task 1"
    assert todos[1]["description"] == "Task 2"
    assert todos[2]["description"] == "Task 3"


def test_complete_todo(temp_todo_file):
    todo.add_todo(["Test task"])
    todo.complete_todo(1)
    todos = todo.load_todos()
    assert todos[0]["done"] is True


def test_complete_todo_not_found(temp_todo_file, capsys):
    todo.complete_todo(999)
    captured = capsys.readouterr()
    assert "not found" in captured.out


def test_delete_todo(temp_todo_file):
    todo.add_todo(["Task 1", "Task 2"])
    todo.delete_todo(1)
    todos = todo.load_todos()
    assert len(todos) == 1
    assert todos[0]["id"] == 2


def test_list_todos_empty(temp_todo_file, capsys):
    todo.list_todos()
    captured = capsys.readouterr()
    assert "No todos" in captured.out


def test_list_todos_with_items(temp_todo_file, capsys):
    todo.add_todo(["First", "Second"])
    todo.complete_todo(1)
    todo.list_todos()
    captured = capsys.readouterr()
    assert "[x]" in captured.out
    assert "[ ]" in captured.out
    assert "First" in captured.out
    assert "Second" in captured.out


def test_empty_todos(temp_todo_file):
    todo.add_todo(["Task 1", "Task 2"])
    todo.empty_todos()
    todos = todo.load_todos()
    assert todos == []


def test_empty_todos_already_empty(temp_todo_file, capsys):
    todo.empty_todos()
    captured = capsys.readouterr()
    assert "cleared" in captured.out
