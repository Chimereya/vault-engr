import uuid
import os
from django.db import models
from django.utils import timezone
from django.contrib.auth.models import User

# Helper to organize file uploads by project and date
def project_directory_path(instance, filename):
    return f'projects/{instance.project.ref_number}/{filename}'

class Project(models.Model):
    STATUS_CHOICES = [
        ('PROPOSAL', 'Proposal/Bidding'),
        ('DESIGN', 'Engineering Design'),
        ('CONSTRUCTION', 'In Construction'),
        ('COMMISSIONED', 'Commissioned/Live'),
        ('ARCHIVED', 'Archived'),
    ]

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    name = models.CharField(max_length=255)
    ref_number = models.CharField(max_length=100, unique=True, blank=True)
    location = models.CharField(max_length=100, default="Benin City")
    lead_engineer = models.ForeignKey(User, on_delete=models.PROTECT, related_name='led_projects')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='DESIGN')
    budget_limit = models.DecimalField(max_digits=15, decimal_places=2, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"[{self.ref_number}] {self.name}"

    class Meta:
        ordering = ['-created_at']
    
    # Here, I am auto-generating ref_number in the format NNPC/BN/YYYY/XXX
    def save(self, *args, **kwargs):
        if not self.ref_number:
            year = timezone.now().year
            prefix = f"NNPC/BN/{year}/"
            
            # Find the latest project number for this year
            last_project = Project.objects.filter(ref_number__startswith=prefix).order_by('ref_number').last()
            
            if last_project:
                # Extracting the last 3 digits, increment by 1
                last_number = int(last_project.ref_number.split('/')[-1])
                new_number = str(last_number + 1).zfill(3)
            else:
                # First project of the year (we're gonna automatically make it last project if there's no last project)
                new_number = "001"
            
            self.ref_number = f"{prefix}{new_number}"
        
        super().save(*args, **kwargs)

class EngineeringDocument(models.Model):
    DOC_TYPES = [
        ('P_ID', 'Piping & Instrumentation Diagram'),
        ('GA', 'General Arrangement'),
        ('ISO', 'Isometric Drawing'),
        ('SPEC', 'Technical Specification'),
        ('M_REPORT', 'Maintenance Report'),
    ]

    project = models.ForeignKey(Project, on_delete=models.CASCADE, related_name='documents')
    title = models.CharField(max_length=255)
    doc_type = models.CharField(max_length=10, choices=DOC_TYPES)
    file = models.FileField(upload_to=project_directory_path)
    version = models.PositiveIntegerField(default=1)
    
    
    is_approved = models.BooleanField(default=False)
    approved_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='approved_docs')
    uploaded_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
    
    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.title} - v{self.version} ({self.get_doc_type_display()})"

    def extension(self):
        name, extension = os.path.splitext(self.file.name)
        return extension.lower()

class AuditLog(models.Model):
    """Tracks every time a file is viewed or changed—critical for the company accountability."""
    user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
    action = models.CharField(max_length=255)
    ip_address = models.GenericIPAddressField(null=True, blank=True)
    document = models.ForeignKey(EngineeringDocument, on_delete=models.SET_NULL, null=True)
    timestamp = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-timestamp']

    def __str__(self):
        return f"{self.user} - {self.action} at {self.timestamp}"