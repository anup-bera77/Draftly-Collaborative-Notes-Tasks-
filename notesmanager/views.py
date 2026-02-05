from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.contrib import messages
from .models import Notebook
from django.shortcuts import get_object_or_404
from .models import Notebook, Note,Task,SharedNotebook
import json


#login view
def login_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect("dashboard")
        else:
            messages.error(request, "Invalid username or password")

    return render(request, "notesmanager/auth/login.html")


#signup view

def signup_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        email = request.POST.get("email")
        password = request.POST.get("password")

        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists")
            return redirect("signup")

        User.objects.create_user(
            username=username,
            email=email,
            password=password
        )

        messages.success(request, "Account created successfully. Please login.")
        return redirect("login")

    return render(request, "notesmanager/auth/signup.html")


#logout view
def logout_view(request):
    logout(request)
    return redirect("login")


#dashboard view
@login_required
def dashboard_view(request):
    notebooks = Notebook.objects.filter(owner=request.user).order_by('-created_at')

    return render(request, "notesmanager/dashboard/dashboard.html",{
        "notebooks": notebooks
    })


#create notebook view
@login_required
def create_notebook(request):
    if request.method == "POST":
        title = request.POST.get("title")
        template = request.POST.get("template", "blank") # New field
        notebook = Notebook.objects.create(title=title, owner=request.user)

        # Template Definitions
        if template == "meeting":
            Note.objects.create(notebook=notebook, title="Agenda", content="• Goal:\n• Participants:\n• Key Discussion Points:")
            Note.objects.create(notebook=notebook, title="Meeting Minutes", content="Summarize the decisions made here.")
            Task.objects.create(notebook=notebook, title="Follow up with team", category="work")
            
        elif template == "project":
            Note.objects.create(notebook=notebook, title="Project Overview", content="Scope, timeline, and deliverables.")
            Task.objects.create(notebook=notebook, title="Set milestones", category="urgent")
            Task.objects.create(notebook=notebook, title="Research competitors", category="work")
            
        elif template == "study":
            Note.objects.create(notebook=notebook, title="Key Concepts", content="Definitions and important formulas.")
            Task.objects.create(notebook=notebook, title="Read Chapter 1", category="personal")

        return redirect("notebook_detail", notebook_id=notebook.id)
    
#notebook detail view

@login_required
def notebook_detail(request, notebook_id):
    notebook = get_object_or_404(Notebook, id=notebook_id)
    tasks = notebook.tasks.all()

    permission = get_notebook_permission(request.user, notebook)

    if permission is None:
        return redirect("dashboard")

    notes = notebook.notes.all()
    tasks = notebook.tasks.all()

    calendar_events = []
    for task in tasks:
        if task.due_date:
            calendar_events.append({
                'title': task.title,
                'start': task.due_date.isoformat(),
                'className': f'bg-{task.category}' # Use our category colors!
            })
    context={"notebook": notebook,
        "notes": notes,
        "tasks": tasks,
        'calendar_events': json.dumps(calendar_events),
        "permission": permission
        }
    return render(request, "notesmanager/notes/notebook_detail.html",context)


#Notes view
@login_required
def create_note(request, notebook_id):
    notebook = get_object_or_404(Notebook, id=notebook_id)
    permission = get_notebook_permission(request.user, notebook)

    if permission not in ["owner", "edit"]:
        return redirect("notebook_detail", notebook_id=notebook.id)

    if request.method == "POST":
        Note.objects.create(
            notebook=notebook,
            title=request.POST.get("title"),
            content=request.POST.get("content")
        )
        notebook.save()

    return redirect("notebook_detail", notebook_id=notebook.id)

#task view
@login_required
def create_task(request, notebook_id):
    notebook = get_object_or_404(Notebook, id=notebook_id)
    permission = get_notebook_permission(request.user, notebook)

    if permission not in ["owner", "edit"]:
        return redirect("notebook_detail", notebook_id=notebook.id)

    if request.method == "POST":
        category = request.POST.get("category", "others") # Capture category
        due_date = request.POST.get("due_date") # ADD THIS LINE
        if not due_date:
            due_date = None
        Task.objects.create(
            notebook=notebook,
            title=request.POST.get("title"),
            category=category,
            due_date=due_date
        )
        notebook.save()
    return redirect("notebook_detail", notebook_id=notebook.id)

@login_required
def toggle_task(request, task_id):
    task = get_object_or_404(
        Task,
        id=task_id,
        notebook__owner=request.user
    )

    task.is_completed = not task.is_completed
    task.save()

    return redirect("notebook_detail", notebook_id=task.notebook.id)


#for shring functionality 

def get_notebook_permission(user, notebook):
    if notebook.owner == user:
        return "owner"

    shared = SharedNotebook.objects.filter(
        notebook=notebook,
        user=user
    ).first()

    if shared:
        return shared.permission

    return None


@login_required
def share_notebook(request, notebook_id):
    notebook = get_object_or_404(
        Notebook,
        id=notebook_id,
        owner=request.user
    )

    if request.method == "POST":
        username = request.POST.get("username")
        permission = request.POST.get("permission")

        user = User.objects.filter(username=username).first()
        if user and user != request.user:
            SharedNotebook.objects.update_or_create(
                notebook=notebook,
                user=user,
                defaults={"permission": permission}
            )

    return redirect("notebook_detail", notebook_id=notebook.id)


@login_required
def dashboard_view(request):
    # notebooks owned by user
    my_notebooks = Notebook.objects.filter(
        owner=request.user
    ).order_by('-created_at')

    # notebooks shared with user
    shared_notebooks = SharedNotebook.objects.filter(
        user=request.user
    ).select_related('notebook')

    return render(request, "notesmanager/dashboard/dashboard.html", {
        "notebooks": my_notebooks,
        "shared_notebooks": shared_notebooks
    })

#for edit /delete
@login_required
def edit_note(request, note_id):
    note = get_object_or_404(Note, id=note_id)
    permission = get_notebook_permission(request.user, note.notebook)

    if permission not in ["owner", "edit"]:
        return redirect("notebook_detail", note.notebook.id)

    if request.method == "POST":
        note.title = request.POST.get("title")
        note.content = request.POST.get("content")
        note.save()
        note.notebook.save()
    return redirect("notebook_detail", note.notebook.id)


#for delete

@login_required
def delete_note(request, note_id):
    note = get_object_or_404(Note, id=note_id)
    permission = get_notebook_permission(request.user, note.notebook)

    if permission not in ["owner", "edit"]:
        return redirect("notebook_detail", note.notebook.id)

    note.delete()
    return redirect("notebook_detail", note.notebook.id)

#for edit 

@login_required
def edit_task(request, task_id,note_id):
    note = get_object_or_404(Note, id=note_id)
    task = get_object_or_404(Task, id=task_id)
    permission = get_notebook_permission(request.user, task.notebook)

    if permission not in ["owner", "edit"]:
        return redirect("notebook_detail", task.notebook.id)

    if request.method == "POST":
        task.title = request.POST.get("title")
        task.save()
        note.notebook.save()
    return redirect("notebook_detail", task.notebook.id)


#for delete task

@login_required
def delete_task(request, task_id):
    task = get_object_or_404(Task, id=task_id)
    permission = get_notebook_permission(request.user, task.notebook)

    if permission not in ["owner", "edit"]:
        return redirect("notebook_detail", task.notebook.id)

    task.delete()
    return redirect("notebook_detail", task.notebook.id)














