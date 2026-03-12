from rest_framework import serializers
from .models import Device


class DeviceSerializer(serializers.ModelSerializer):
    created_by_username = serializers.CharField(source='created_by.username', read_only=True)

    class Meta:
        model = Device
        fields = [
            'id',
            'name',
            'code',
            'device_type',
            'location',
            'status',
            'description',
            'created_by',
            'created_by_username',
            'created_at',
            'updated_at',
        ]
        read_only_fields = ['id', 'created_by', 'created_by_username', 'created_at', 'updated_at']