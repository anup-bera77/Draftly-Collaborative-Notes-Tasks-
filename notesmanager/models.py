from django.db import models
from django.contrib.auth.models import User

class Notebook(models.Model):
    title = models.CharField(max_length=200)
    owner = models.ForeignKey(User, on_delete=models.CASCADE, related_name="notebooks")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title


class Note(models.Model):
    notebook = models.ForeignKey(
        Notebook,
        on_delete=models.CASCADE,
        related_name="notes"
    )
    title = models.CharField(max_length=200)
    content = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    

    def __str__(self):
        return self.title


class Task(models.Model):

    CATEGORY_CHOICES = [
        ('work', 'Work'),
        ('personal', 'Personal'),
        ('urgent', 'Urgent'),
        ('others', 'Others'),
    ]
    notebook = models.ForeignKey(
        Notebook,
        on_delete=models.CASCADE,
        related_name="tasks"
    )
    title = models.CharField(max_length=200)
    category = models.CharField(max_length=10, choices=CATEGORY_CHOICES, default='others') # Added this
    due_date = models.DateField(null=True, blank=True) # Added for Timeline
    is_completed = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title
    

class SharedNotebook(models.Model):
    PERMISSION_CHOICES = (
        ('read', 'Read'),
        ('edit', 'Edit'),
    )

    notebook = models.ForeignKey(
        Notebook,
        on_delete=models.CASCADE,
        related_name="shares"
    )
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="shared_notebooks"
    )
    permission = models.CharField(
        max_length=10,
        choices=PERMISSION_CHOICES
    )
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - {self.notebook.title} ({self.permission})"

