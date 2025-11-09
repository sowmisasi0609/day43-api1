from django.urls import path
from .views import TaskListCreateView, TaskDetailView, mark_completed

urlpatterns = [
    path('tasks/', TaskListCreateView.as_view(), name='task-list'),
    path('tasks/<int:pk>/', TaskDetailView.as_view(), name='task-detail'),
    path('tasks/<int:pk>/complete/', mark_completed, name='task-complete'),
]
