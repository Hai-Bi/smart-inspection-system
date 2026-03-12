from rest_framework import serializers
from .models import Task


class TaskSerializer(serializers.ModelSerializer):
    device_name = serializers.CharField(source='device.name', read_only=True)
    assignee_username = serializers.CharField(source='assignee.username', read_only=True)
    created_by_username = serializers.CharField(source='created_by.username', read_only=True)

    class Meta:
        model = Task
        fields = [
            'id',
            'title',
            'description',
            'device',
            'device_name',
            'assignee',
            'assignee_username',
            'priority',
            'status',
            'deadline',
            'created_by',
            'created_by_username',
            'created_at',
            'updated_at',
        ]
        read_only_fields = [
            'id',
            'device_name',
            'assignee_username',
            'created_by',
            'created_by_username',
            'created_at',
            'updated_at',
        ]