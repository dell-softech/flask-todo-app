
from flask import Blueprint, render_template, request, redirect, url_for

main = Blueprint("main", __name__)

# Временное хранилище задач
todos = []
next_id = 1


@main.route("/")
def home():
    return render_template("index.html", todos=todos)


# CREATE
@main.route("/add", methods=["POST"])
def add():
    global next_id

    title = request.form.get("title", "").strip()

    if title:
        todos.append({
            "id": next_id,
            "title": title,
            "completed": False
        })
        next_id += 1

    return redirect(url_for("main.home"))


# UPDATE: отметить задачу выполненной или вернуть в работу
@main.route("/toggle/<int:todo_id>", methods=["POST"])
def toggle(todo_id):
    for todo in todos:
        if todo["id"] == todo_id:
            todo["completed"] = not todo["completed"]
            break

    return redirect(url_for("main.home"))


# UPDATE: изменить название задачи
@main.route("/edit/<int:todo_id>", methods=["POST"])
def edit(todo_id):
    title = request.form.get("title", "").strip()

    if title:
        for todo in todos:
            if todo["id"] == todo_id:
                todo["title"] = title
                break

    return redirect(url_for("main.home"))


# DELETE
@main.route("/delete/<int:todo_id>", methods=["POST"])
def delete(todo_id):
    global todos

    todos = [
        todo for todo in todos
        if todo["id"] != todo_id
    ]

    return redirect(url_for("main.home"))


@main.route("/health")
def health():
    return {"status": "healthy"}
