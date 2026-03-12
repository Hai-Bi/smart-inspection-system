from django.contrib import admin

# Register your models here.
from django.contrib import admin
from .models import Task


@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    list_display = (
        'id', 'title', 'device', 'assignee',
        'priority', 'status', 'deadline', 'created_by', 'created_at'
    )
    search_fields = ('title', 'description')
    list_filter = ('priority', 'status', 'created_at')