from django.views.generic import ListView, DetailView
from django.contrib.auth.mixins import LoginRequiredMixin
from .models import Project

class ProjectDashboardView(LoginRequiredMixin, ListView):
    model = Project
    template_name = 'vault/dashboard.html'
    context_object_name = 'projects'

    def get_queryset(self):

        return Project.objects.select_related('lead_engineer').all() # Optimized query to fetch lead engineer details along with projects

class ProjectDetailView(LoginRequiredMixin, DetailView):
    model = Project
    template_name = 'vault/project_detail.html'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        # Fetching all documents related to this specific project
        context['documents'] = self.object.documents.all().order_by('-uploaded_at')
        return context