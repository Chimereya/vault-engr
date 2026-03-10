from django.contrib import admin
from .models import Project, EngineeringDocument, AuditLog

# This setting allows us to add documents while looking at a Project
class DocumentInline(admin.TabularInline):
    model = EngineeringDocument
    extra = 1  # Number of empty slots for new uploads
    fields = ('title', 'doc_type', 'file', 'version', 'is_approved')

@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ('ref_number', 'name', 'status', 'location', 'lead_engineer', 'document_count')
    list_filter = ('status', 'location', 'created_at')
    search_fields = ('ref_number', 'name', 'location')
    inlines = [DocumentInline]
    
    # Custom method to show how many docs are in a project
    def document_count(self, obj):
        return obj.documents.count()
    document_count.short_description = 'Files'

@admin.register(EngineeringDocument)
class DocumentAdmin(admin.ModelAdmin):
    list_display = ('title', 'project', 'doc_type', 'version', 'is_approved', 'uploaded_at')
    list_filter = ('doc_type', 'is_approved', 'uploaded_at')
    search_fields = ('title', 'project__name', 'project__ref_number')
    actions = ['mark_as_approved']

    @admin.action(description='Approve selected documents')
    def mark_as_approved(self, request, queryset):
        queryset.update(is_approved=True)

@admin.register(AuditLog)
class AuditLogAdmin(admin.ModelAdmin):
    list_display = ('user', 'action', 'document', 'timestamp')
    readonly_fields = ('user', 'action', 'document', 'timestamp') # Audits shouldn't be editable(readonly)