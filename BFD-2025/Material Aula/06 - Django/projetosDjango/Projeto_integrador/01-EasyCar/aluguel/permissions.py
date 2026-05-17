# aluguel/permissions.py

from rest_framework import permissions
from django.contrib.auth.models import Group

# Verifica se o usuário pertence a um grupo (nome).
def is_in_group(user, group_name):
    try:
        return Group.objects.get(name=group_name).user_set.filter(id=user.id).exists()
    except Group.DoesNotExist:
        return False


# Permissão: apenas usuários do grupo 'Funcionarios'.
class IsFuncionario(permissions.BasePermission):
    def has_permission(self, request, view):
        return is_in_group(request.user, 'Funcionarios')


# Permissão: Funcionarios têm acesso total; donos só aos seus próprios objetos.
class IsOwnerOrFuncionario(permissions.BasePermission):
    def has_object_permission(self, request, view, obj):
        # Funcionarios podem tudo
        if is_in_group(request.user, 'Funcionarios'):
            return True

        # Leitura: permitir se o usuário for dono (Aluguel.perfil_cliente.user ou PerfilCliente.user)
        if request.method in permissions.SAFE_METHODS:
            if hasattr(obj, 'perfil_cliente'):
                return obj.perfil_cliente.user == request.user
            if hasattr(obj, 'user'):
                return obj.user == request.user

        # Escrita: permitir apenas se for o dono do recurso
        if hasattr(obj, 'perfil_cliente'):
            return obj.perfil_cliente.user == request.user
        if hasattr(obj, 'user'):
            return obj.user == request.user

        # Caso não reconheça o objeto, negar acesso
        return False
