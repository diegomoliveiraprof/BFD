#core/permissions.py
from rest_framework.permissions import BasePermission

class IsFuncionario(BasePermission):
    def has_permission(self, request, view):
        return request.user and request.user.is_authenticated and request.user.groups.filter(name="Funcionarios").exists()

class IsCliente(BasePermission):
    def has_permission(self, request, view):
        return request.user and request.user.is_authenticated and request.user.groups.filter(name="Clientes").exists()
