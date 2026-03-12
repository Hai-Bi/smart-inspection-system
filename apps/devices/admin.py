from django.contrib import admin

# Register your models here.
from django.contrib import admin
from .models import Device


@admin.register(Device)
class DeviceAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'code', 'device_type', 'status', 'location', 'created_by', 'created_at')
    search_fields = ('name', 'code', 'location')
    list_filter = ('device_type', 'status', 'created_at')