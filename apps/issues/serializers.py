from rest_framework import serializers
from .models import Issue


class IssueSerializer(serializers.ModelSerializer):
    task_title = serializers.CharField(source='task.title', read_only=True)
    device_name = serializers.CharField(source='device.name', read_only=True)
    reported_by_username = serializers.CharField(source='reported_by.username', read_only=True)

    class Meta:
        model = Issue
        fields = [
            'id',
            'title',
            'description',
            'task',
            'task_title',
            'device',
            'device_name',
            'severity',
            'status',
            'image',
            'reported_by',
            'reported_by_username',
            'created_at',
            'updated_at',
        ]
        read_only_fields = [
            'id',
            'task_title',
            'device_name',
            'reported_by',
            'reported_by_username',
            'created_at',
            'updated_at',
        ]