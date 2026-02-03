from django.urls import path
from . import views

urlpatterns = [
    path('', views.login_view, name='login'),
    path('signup/', views.signup_view, name='signup'),
    path('logout/', views.logout_view, name='logout'),
    path('dashboard/', views.dashboard_view, name='dashboard'),
    path('notebook/create/', views.create_notebook, name='create_notebook'),
    path('notebook/<int:notebook_id>/', views.notebook_detail, name='notebook_detail'),
    path('notebook/<int:notebook_id>/note/create/', views.create_note, name='create_note'),
    path(
    'notebook/<int:notebook_id>/task/create/',
    views.create_task,
    name='create_task'
    ),
    path(
    'task/<int:task_id>/toggle/',
    views.toggle_task,
    name='toggle_task'
    ),
    path(
    'notebook/<int:notebook_id>/share/',
    views.share_notebook,
    name='share_notebook'
    ),
    path('note/<int:note_id>/edit/', views.edit_note, name='edit_note'),
    path('note/<int:note_id>/delete/', views.delete_note, name='delete_note'),
    path('task/<int:task_id>/edit/', views.edit_task, name='edit_task'),
    path('task/<int:task_id>/delete/', views.delete_task, name='delete_task'),
]
