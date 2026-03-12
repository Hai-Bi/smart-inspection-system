from django.contrib import admin

# Register your models here.
from django.contrib import admin
from .models import Issue


@admin.register(Issue)
class IssueAdmin(admin.ModelAdmin):
    list_display = (
        'id', 'title', 'task', 'device',
        'severity', 'status', 'reported_by', 'created_at'
    )
    search_fields = ('title', 'description')
    list_filter = ('severity', 'status', 'created_at')