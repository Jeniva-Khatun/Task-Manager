
from flask import Flask, render_template, request, redirect, url_for
from database import (
    create_table,
    add_due_date_column,
    get_all_tasks,
    insert_task,
    get_task_by_id,
    update_task,
    delete_tasks,
     complete_task
)

app = Flask(__name__)
create_table()
add_due_date_column()


@app.route("/")
def home():
    tasks = get_all_tasks()

    total_tasks = len(tasks)

    completed_tasks = sum(
        1 for task in tasks if task[4] == "Completed"
    )

    pending_tasks = sum(
        1 for task in tasks if task[4] == "Pending"
    )

    return render_template(
        "index.html",
        tasks=tasks,
        total_tasks=total_tasks,
        completed_tasks=completed_tasks,
        pending_tasks=pending_tasks
    )

    

@app.route("/add", methods=["GET", "POST"])
def add_task():

    if request.method == "POST":
        title = request.form["title"]
        description = request.form["description"]
        priority = request.form["priority"]
        status = "Pending"
        due_date = request.form["due_date"]

        insert_task(title, description, priority, status, due_date)

        return redirect(url_for("home"))

    return render_template("add_task.html")

@app.route("/search")
def search_tasks():
    keyword = request.args.get("keyword", "")

    tasks = get_all_tasks()

    filtered_tasks = [
        task for task in tasks
        if keyword.lower() in task[1].lower()
    ]

    return render_template(
        "index.html",
        tasks=filtered_tasks,
        total_tasks=len(filtered_tasks),
        completed_tasks=sum(1 for task in filtered_tasks if task[4] == "Completed"),
        pending_tasks=sum(1 for task in filtered_tasks if task[4] == "Pending")
    )

@app.route("/filter/<status>")
def filter_tasks(status):

    tasks = get_all_tasks()

    filtered_tasks = [
        task for task in tasks
        if task[4].lower() == status.lower()
    ]

    return render_template(
        "index.html",
        tasks=filtered_tasks,
        total_tasks=len(filtered_tasks),
        completed_tasks=sum(1 for task in filtered_tasks if task[4] == "Completed"),
        pending_tasks=sum(1 for task in filtered_tasks if task[4] == "Pending")
    )


@app.route("/edit/<int:task_id>", methods=["GET", "POST"])
def edit_task(task_id):

    task = get_task_by_id(task_id)

    if task is None:
        return "Task not found", 404

    if request.method == "POST":
        title = request.form["title"]
        description = request.form["description"]
        priority = request.form["priority"]
        due_date = request.form["due_date"]

        update_task(task_id, title, description, priority, due_date)

        return redirect(url_for("home"))

    return render_template("edit_task.html", task=task)


@app.route("/delete/<int:task_id>", methods=["POST"])
def delete_task(task_id):
    delete_tasks(task_id)
    return redirect(url_for("home"))


@app.route("/complete/<int:task_id>", methods=["POST"])
def mark_completed(task_id):
    complete_task(task_id)
    return redirect(url_for("home"))


if __name__ == "__main__":
    app.run(debug=True)
