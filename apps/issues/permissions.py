from rest_framework import permissions


class IsReporterOrReadOnly(permissions.BasePermission):
    """
    只有上报人可以修改和删除
    """

    def has_object_permission(self, request, view, obj):
        if request.method in permissions.SAFE_METHODS:
            return True
        return obj.reported_by == request.user