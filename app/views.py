from datetime import datetime
from .models import Task
from datetime import datetime, date
from django.utils import timezone
from django.shortcuts import render, redirect
from django.contrib import messages
from bson import ObjectId
from .models import Task


def task_list(request):
    tasks = Task.objects.order_by("completed", "position")
    pending_count = Task.objects(completed=False).count()
    today = timezone.now().date()

    return render(request, "home.html", {
        "tasks": tasks,
        "pending_count": pending_count,
        "today": today
    })


def add_task(request):
    if request.method == "POST":
        title = request.POST.get("title", "").strip()
        due_date_str = request.POST.get("due_date", "").strip()

        if not title:
            messages.error(request, "Title cannot be empty.")
            return redirect("add_task")

        if len(title) < 3:
            messages.error(request, "Title must be at least 3 characters long.")
            return redirect("add_task")

        try:
            due_date = datetime.strptime(due_date_str, "%Y-%m-%d").date()
        except:
            messages.error(request, "Invalid date.")
            return redirect("add_task")

        if due_date < date.today():
            messages.error(request, "Due date cannot be before today.")
            return redirect("add_task")

        # >>> MongoDB save
        task = Task(
            title=title,
            due_date=due_date,
        )
        task.save()

        messages.success(request, "Task added successfully!")
        return redirect("task_list")

    today = date.today()
    return render(request, "add.html", {"today": today})