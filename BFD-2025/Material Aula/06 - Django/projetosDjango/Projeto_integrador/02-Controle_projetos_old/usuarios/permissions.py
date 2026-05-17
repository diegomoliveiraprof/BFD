from rest_framework.permissions import BasePermission, SAFE_METHODS

# Permissão que permite leitura a usuários autenticados e escrita apenas a coordenadores/staff.
class IsCoordinatorOrReadOnly(BasePermission):
    def has_permission(self, request, view):
        # SAFE_METHODS = ("GET", "HEAD", "OPTIONS")
        # Se for um método seguro, permite para qualquer usuário autenticado.
        if request.method in SAFE_METHODS:
            return request.user.is_authenticated
        # Para métodos que alteram dados, permite somente staff ou usuários no grupo "Coordenador".
        return request.user.is_staff or request.user.groups.filter(name="Coordenador").exists()

# Permissão que permite acesso somente a usuários autenticados no grupo "Professor".
# Útil para endpoints que só professores podem consultar/modificar.
class IsProfessorReadOnly(BasePermission):
    def has_permission(self, request, view):
        return request.user.is_authenticated and request.user.groups.filter(name="Professor").exists()

# Permissão que permite acesso somente a usuários autenticados no grupo "Estudante".
# Pode ser usada para limitar endpoints a estudantes.
class IsStudentReadOnly(BasePermission):
    def has_permission(self, request, view):
        return request.user.is_authenticated and request.user.groups.filter(name="Estudante").exists()

class IsProfessorOrAdmin(BasePermission):
    """
    Permite acesso apenas a usuários staff (admin) ou do grupo Professor.
    """
    def has_permission(self, request, view):
        user = request.user
        return (
            user.is_authenticated and (
                user.is_staff or user.groups.filter(name="Professor").exists()
            )
        )