📘 Draftly – Collaborative Notes & Tasks App

Draftly is a full-stack collaborative notes and task management web application built using Django. It allows users to create notebooks, add notes and tasks, and collaborate with others using role-based permissions (read/edit).

The project is fully dynamic, database-driven, and deployed on Render with PostgreSQL.

1.Features:

1.1 Authentication

User signup & login

Secure session-based authentication

Protected routes

 1.2 Notebooks

Create multiple notebooks

View notebooks owned by you

View notebooks shared with you

1.3 Notes

Add notes inside notebooks

Edit notes

Delete notes

Permission-based access (Owner / Edit / Read)

 1.4 Tasks

Add tasks to notebooks

Mark tasks as completed / undo

Edit tasks

Delete tasks

 1.5 Collaboration

Share notebooks with other users

1.6 Assign permissions:

Read only

Edit access

“Shared With Me” section for collaborators

2. UI / UX

Clean, modern dashboard UI

Sidebar navigation

Responsive design using Bootstrap

Minimal JavaScript for interactivity


3. Tech Stack
3.1 Backend

Python

Django 5.x

Django REST Framework (auth/token ready)

PostgreSQL 

3.2 Frontend

HTML

CSS

Bootstrap 5

JavaScript (minimal)

3.3 Deployment

Render

Gunicorn

Whitenoise (static files)

Environment variables for security

4. Project Structure:-
notes/
├── notes/                 # Django project settings
├── notesmanager/          # Main application
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   ├── templates/
│   └── static/
├── manage.py
├── requirements.txt
├── Procfile
└── README.md


5. Local Development Setup:
5.1 Clone the repository

git clone https://github.com/anup-bera77/Draftly-Collaborative-Notes-Tasks-.git
cd Draftly-Collaborative-Notes-Tasks-


5.2 Create virtual environment

python -m venv env
source env/bin/activate   # Mac/Linux
env\Scripts\activate      # Windows


5.3 Install dependencies

pip install -r requirements.txt


5.4 Run migrations

python manage.py migrate

5.5 Create superuser

python manage.py createsuperuser


5.6 Run server

python manage.py runserver

6. Live Demo:
🔗 Live URL:
https://draftly-collaborative-notes-tasks.onrender.com/dashboard/
