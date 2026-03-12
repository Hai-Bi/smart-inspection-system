from django.shortcuts import render

# Create your views here.
from rest_framework import generics, permissions
from .models import Issue
from .serializers import IssueSerializer
from .permissions import IsReporterOrReadOnly


class IssueListCreateView(generics.ListCreateAPIView):
    serializer_class = IssueSerializer
    permission_classes = [permissions.IsAuthenticated]
    filterset_fields = ['severity', 'status', 'task', 'device']
    search_fields = ['title', 'description']
    ordering_fields = ['created_at', 'severity', 'status']

    def get_queryset(self):
        return Issue.objects.all().order_by('-created_at')

    def perform_create(self, serializer):
        serializer.save(reported_by=self.request.user)


class IssueDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Issue.objects.all()
    serializer_class = IssueSerializer
    permission_classes = [permissions.IsAuthenticated, IsReporterOrReadOnly]