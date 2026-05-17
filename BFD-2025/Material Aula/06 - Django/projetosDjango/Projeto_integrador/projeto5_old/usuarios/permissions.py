# usuarios/permissions.py
from rest_framework.permissions import BasePermission, SAFE_METHODS

class IsCoordinatorOrReadOnly(BasePermission):
    def has_permission(self, request, view):
        # Leitura (GET, HEAD, OPTIONS) → qualquer usuário autenticado pode
        if request.method in SAFE_METHODS:
            return request.user.is_authenticated

        # Escrita (POST, PUT, PATCH, DELETE) → só coordenadores/admins
        return request.user.is_staff or request.user.is_superuser \
               or request.user.groups.filter(name="Coordenador").exists()

class IsProfessorOrReadOnly(BasePermission):
    def has_permission(self, request, view):
        if request.method in SAFE_METHODS:
            return request.user.is_authenticated and request.user.groups.filter(name="Professor").exists()
        return False

class IsStudentOrReadOnly(BasePermission):
    def has_permission(self, request, view):
        if request.method in SAFE_METHODS:
            return request.user.is_authenticated and request.user.groups.filter(name="Estudante").exists()
        return False
