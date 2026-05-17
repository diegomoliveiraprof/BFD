from rest_framework.permissions import BasePermission, SAFE_METHODS  # SAFE_METHODS = ('GET', 'HEAD', 'OPTIONS')

# Permissão customizada para a API:
# - permite leitura (métodos "seguros") para qualquer usuário (anônimo ou autenticado)
# - exige que o usuário esteja autenticado para métodos que alteram dados (POST, PUT, PATCH, DELETE)

class IsAuthenticatedOrReadOnly(BasePermission):

    def has_permission(self, request, view):
        # Explicação:
        # - request.method in SAFE_METHODS: verifica se o método HTTP é "seguro" (GET, HEAD, OPTIONS).
        #   Métodos seguros não alteram estado e, portanto, são permitidos para todos.
        # - request.user and request.user.is_authenticated: garante que exista um usuário e que
        #   ele esteja autenticado (True para usuários autenticados, False para anônimos).
        #
        # A expressão retorna True se o método for seguro OU se o usuário estiver autenticado.
        # Caso contrário, retorna False e o acesso é negado.
        return (
            request.method in SAFE_METHODS or
            (request.user and request.user.is_authenticated)
        )