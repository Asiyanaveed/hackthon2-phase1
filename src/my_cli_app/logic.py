todos = []

def add_task(title):
    todos.append({"title": title, "completed": False})

def list_tasks():
    if not todos:
        print("No tasks found.")
        return
    for i, task in enumerate(todos, start=1):
        status = "✓" if task["completed"] else "✗"
        print(f"{i}. [{status}] {task['title']}")

def update_task(index, new_title):
    todos[index]["title"] = new_title

def delete_task(index):
    todos.pop(index)

def toggle_task(index):
    todos[index]["completed"] = not todos[index]["completed"]
