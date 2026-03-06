from django.urls import path
from .views import ProjectDashboardView, ProjectDetailView

urlpatterns = [
    path('', ProjectDashboardView.as_view(), name='dashboard'),
    path('project/<uuid:pk>/', ProjectDetailView.as_view(), name='project_detail'),
]