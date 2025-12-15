from django.db import models
from mongoengine import Document, StringField, BooleanField, DateField, IntField
from datetime import date

# Create your models here.
class Task(Document):
    title = StringField(required=True, max_length=200)
    completed = BooleanField(default=False)
    created_date = DateField(default=date.today)
    due_date = DateField(default=date.today)
    position = IntField(default=0)
    meta = {
        "ordering": ["completed", "position"]
    }
    def clean(self):
        if not self.title or self.title.strip() == "":
            raise ValueError("Task title cannot be empty.")
        if len(self.title.strip()) < 3:
            raise ValueError("Task title must be at least 3 characters long.")
    def is_overdue(self):
        return self.due_date < date.today() and not self.completed