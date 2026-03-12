from rest_framework import permissions


class IsOwnerOrReadOnly(permissions.BasePermission):
    """
    只有创建人可以修改和删除，已登录用户可以查看。
    """

    def has_object_permission(self, request, view, obj):
        # 读取操作允许
        if request.method in permissions.SAFE_METHODS:
            return True

        # 修改/删除操作：只有创建人可以
        return obj.created_by == request.user