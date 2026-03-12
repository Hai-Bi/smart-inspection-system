from rest_framework import permissions


class IsTaskCreatorOrReadOnly(permissions.BasePermission):
    """
    只有任务创建人可以修改/删除任务
    """

    def has_object_permission(self, request, view, obj):
        if request.method in permissions.SAFE_METHODS:
            return True
        return obj.created_by == request.user