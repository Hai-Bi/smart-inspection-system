from django.urls import path
from .views import DeviceListCreateView, DeviceDetailView

urlpatterns = [
    path('', DeviceListCreateView.as_view(), name='device_list_create'),
    path('<int:pk>/', DeviceDetailView.as_view(), name='device_detail'),
]