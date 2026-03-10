from rest_framework import permissions

class IsAdminOrReadOnly(permissions.BasePermission):
    """
    Custom permission:
    - Read-only requests are allowed for anyone
    - Write requests are only allowed for admin users
    """
    
    def has_permission(self, request, view):
        # SAFE_METHODS are GET, HEAD, OPTIONS
        if request.method in permissions.SAFE_METHODS:
            return True
        # Only admin users can create/update/delete
        return request.user and request.user.is_staff