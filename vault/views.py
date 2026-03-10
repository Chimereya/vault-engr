from django.views.generic import ListView, DetailView
from django.contrib.auth.mixins import LoginRequiredMixin
from .models import Project, EngineeringDocument, AuditLog
from django.db.models import Q

class ProjectDashboardView(LoginRequiredMixin, ListView):
    model = Project
    template_name = 'vault/dashboard.html'
    context_object_name = 'projects'

    def get_queryset(self):

        queryset = Project.objects.select_related('lead_engineer').all() # Optimized query to fetch lead engineer details along with projects
        query = self.request.GET.get('q')
        if query:
            queryset = queryset.filter(
                Q(name__icontains=query) |
                Q(location__icontains=query) |
                Q(lead_engineer__first_name__icontains=query) |
                Q(lead_engineer__last_name__icontains=query)
            ).distinct() # Using distinct to avoid duplicates if multiple fields match
        return queryset
    
    ''' Here, we're basically counting all documents across all projects where is_approved is False and 
        passing that count to the template as pending_reviews. This allows us to display a notification badge 
        on the dashboard if there are any documents awaiting review.
          Additionally, we're also passing the search query back to the template so that it can be displayed in the search input field,
            allowing users to see their current search term.'''
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['pending_reviews'] = EngineeringDocument.objects.filter(is_approved=False).count()
        context['search_query'] = self.request.GET.get('q', '')
        return context



def get_ip_address(request):
    x_forwarded_for = request.META.get('HTTP_X_FORWARDED_FOR')
    if x_forwarded_for:
        ip = x_forwarded_for.split(',')[0] 
    else:
        ip = request.META.get('REMOTE_ADDR')
    return ip

class ProjectDetailView(LoginRequiredMixin, DetailView):
    model = Project
    template_name = 'vault/project_detail.html'


    def get(self, request, *args, **kwargs):
        response = super().get(request, *args, **kwargs)
        # Capture the audit trail
        AuditLog.objects.create(
            user=request.user,
            action=f"Accessed Project Vault: {self.get_object().ref_number}",
            ip_address=get_ip_address(request)
        )
        return response
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        # Fetching all documents related to this specific project
        context['documents'] = self.object.documents.all().order_by('-uploaded_at')
        return context