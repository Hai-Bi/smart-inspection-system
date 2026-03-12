from django.shortcuts import render

# Create your views here.
"Day1-3的版本"
# from rest_framework import generics, permissions, filters
# from .models import Device
# from .serializers import DeviceSerializer
#
#
# class DeviceListCreateView(generics.ListCreateAPIView):
#     queryset = Device.objects.all()
#     serializer_class = DeviceSerializer
#     permission_classes = [permissions.IsAuthenticated]
#     filter_backends = [filters.SearchFilter, filters.OrderingFilter]
#     search_fields = ['name', 'code', 'location']
#     ordering_fields = ['created_at', 'name', 'status']
#
#     def perform_create(self, serializer):
#         serializer.save(created_by=self.request.user)
#
#
# class DeviceDetailView(generics.RetrieveUpdateDestroyAPIView):
#     queryset = Device.objects.all()
#     serializer_class = DeviceSerializer
#     permission_classes = [permissions.IsAuthenticated]

from rest_framework import generics, permissions
from .models import Device
from .serializers import DeviceSerializer
from .permissions import IsOwnerOrReadOnly


class DeviceListCreateView(generics.ListCreateAPIView):
    serializer_class = DeviceSerializer
    permission_classes = [permissions.IsAuthenticated]
    filterset_fields = ['status', 'device_type']
    search_fields = ['name', 'code', 'location']
    ordering_fields = ['created_at', 'name', 'status']

    def get_queryset(self):
        return Device.objects.all().order_by('-created_at')

    def perform_create(self, serializer):
        serializer.save(created_by=self.request.user)


class DeviceDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Device.objects.all()
    serializer_class = DeviceSerializer
    permission_classes = [permissions.IsAuthenticated, IsOwnerOrReadOnly]