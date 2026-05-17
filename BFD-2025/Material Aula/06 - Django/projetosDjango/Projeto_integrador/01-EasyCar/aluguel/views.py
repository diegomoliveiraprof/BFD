# aluguel/views.py

from rest_framework import viewsets, mixins, permissions, status
from rest_framework.decorators import action
from rest_framework.response import Response
from django.contrib.auth.models import User, Group

from .models import PerfilCliente, Carro, Aluguel
from .serializers import PerfilClienteSerializer, CarroSerializer, AluguelSerializer, UserSerializer
from .permissions import IsFuncionario, IsOwnerOrFuncionario


# ViewSet para administração de usuários.
# - Acesso restrito ao grupo 'Funcionarios' (ver IsFuncionario).
# - Herda operações padrão do ModelViewSet: list/retrieve/create/update/destroy.
class UserViewSet(viewsets.ModelViewSet):
    """
    API para gerenciamento de usuários.
    Acesso restrito a funcionários (grupo 'Funcionarios').
    """
    queryset = User.objects.all().order_by('username')
    serializer_class = UserSerializer
    permission_classes = [IsFuncionario]

    @action(detail=True, methods=['get'], url_path='alugueis-registrados')
    def alugueis_registrados(self, request, pk=None):
        """
        Retorna a lista de aluguéis registrados por um funcionário específico.
        - Recebe: pk do usuário (funcionário).
        - Retorna: lista de Aluguel serializados.
        """
        # obter o usuário alvo a partir do pk na URL
        funcionario = self.get_object()
        # usar related_name definido em Aluguel para recuperar registros registrados pelo funcionário
        alugueis = funcionario.alugueis_registrados.all()
        # serializar e devolver a lista
        serializer = AluguelSerializer(alugueis, many=True)
        return Response(serializer.data)


# ViewSet para CRUD de PerfilCliente.
# - Permissões: IsOwnerOrFuncionario controla acesso a nível de objeto (donos ou funcionários).
class PerfilClienteViewSet(viewsets.ModelViewSet):
    """
    API para CRUD de Perfis de Cliente.
    Permissões: donos do perfil ou funcionários (IsOwnerOrFuncionario).
    """
    queryset = PerfilCliente.objects.all()
    serializer_class = PerfilClienteSerializer
    permission_classes = [IsOwnerOrFuncionario]
    
    def perform_create(self, serializer):
        """
        Cria o PerfilCliente; adiciona o User criado ao grupo 'Clientes' se existir.
        - O PerfilClienteSerializer cria o User aninhado via create().
        - Aqui adicionamos o usuário ao grupo 'Clientes' para facilitar permissões posteriores.
        - Se o grupo não existir, apenas logamos um aviso (não interrompemos a criação).
        """
        # salva instância (User é criado pelo serializer aninhado)
        instance = serializer.save()
        try:
            # tenta obter o grupo 'Clientes' e associar o usuário criado
            clientes_group = Group.objects.get(name='Clientes')
            instance.user.groups.add(clientes_group)
        except Group.DoesNotExist:
            # em ambientes de desenvolvimento/ensino imprimir aviso é aceitável;
            # em produção usar logger e tratar apropriadamente.
            print("AVISO: O grupo 'Clientes' não existe. Crie-o no Admin.")

    @action(detail=True, methods=['get'], url_path='alugueis', permission_classes=[IsFuncionario])
    def alugueis(self, request, pk=None):
        """
        Retorna os aluguéis de um determinado perfil de cliente.
        - Acesso restrito a funcionários (override de permission_classes no action).
        - Filtra Aluguel pelo perfil_cliente informado.
        """
        # obtém perfil pelo pk passado na URL
        perfil_cliente = self.get_object()
        # recupera aluguéis associados a esse perfil
        alugueis = Aluguel.objects.filter(perfil_cliente=perfil_cliente)
        # serializa e retorna
        serializer = AluguelSerializer(alugueis, many=True)
        return Response(serializer.data)


# ViewSet para gerenciamento de carros.
# - Permissões dinâmicas: leitura para usuários autenticados, escrita para funcionários.
class CarroViewSet(viewsets.ModelViewSet):
    """
    API para gerenciamento de Carros.
    - list/retrieve/historico: requer usuário autenticado.
    - create/update/delete: requer usuário do grupo 'Funcionarios'.
    """
    queryset = Carro.objects.all().order_by('modelo')
    serializer_class = CarroSerializer
    
    def get_permissions(self):
        """
        Constrói a lista de permissões dinamicamente com base na ação atual (`self.action`).
        - Para ações de leitura e para a action 'historico' retornamos IsAuthenticated().
        - Para ações de escrita (create/update/destroy) retornamos IsFuncionario().
        Retornamos instâncias das classes de permissão para que o DRF invoque seus métodos.
        """
        if self.action in ['list', 'retrieve', 'historico']:
            return [permissions.IsAuthenticated()]
        return [IsFuncionario()]

    @action(detail=True, methods=['get'], url_path='alugueis')
    def historico(self, request, pk=None):
        """
        Retorna o histórico de aluguéis para um carro específico.
        - Usa related_name 'alugueis' definido no modelo Carro.
        - Requer autenticação conforme get_permissions.
        """
        carro = self.get_object()
        alugueis = carro.alugueis.all()
        serializer = AluguelSerializer(alugueis, many=True)
        return Response(serializer.data)


# ViewSet para gerenciamento dos aluguéis.
# - list/retrieve: qualquer usuário autenticado pode ver.
# - create/update/destroy: apenas funcionários podem modificar.
class AluguelViewSet(viewsets.ModelViewSet):
    """
    API para gerenciamento de Aluguéis.
    - list/retrieve: usuários autenticados.
    - create/update/destroy: apenas funcionários.
    """
    queryset = Aluguel.objects.all().order_by('-data_inicio')
    serializer_class = AluguelSerializer
    
    def get_permissions(self):
        """
        Define permissões dinâmicas por ação:
        - list e retrieve usam IsAuthenticated() para permitir leitura a usuários logados.
        - outras ações (criação/edição/exclusão) exigem IsFuncionario().
        """
        if self.action in ['list', 'retrieve']:
            return [permissions.IsAuthenticated()]
        return [IsFuncionario()]

    def perform_create(self, serializer):
        """
        Ao criar um aluguel:
        - Verifica explicitamente se o requisitante é funcionário antes de salvar.
        - Preenche o campo 'funcionario' com o usuário que realiza a requisição.
        - Em caso de não autorização retorna Response(403).
        Observações:
        - Ideal adicionar validações adicionais aqui (disponibilidade do carro, validação de datas).
        - Em operações que modificam múltiplos objetos usar transaction.atomic().
        """
        # checagem explícita de permissão de funcionário
        if not IsFuncionario().has_permission(self.request, self):
            return Response({"detail": "Não autorizado."}, status=status.HTTP_403_FORBIDDEN)
        # salva o aluguel registrando quem realizou a operação
        serializer.save(funcionario=self.request.user)


# ViewSet que permite ao cliente autenticado listar apenas seus aluguéis.
# - Implementado como GenericViewSet + ListModelMixin para expor apenas list().
class MeAlugueisViewSet(mixins.ListModelMixin, viewsets.GenericViewSet):
    """
    Endpoint para o usuário autenticado listar seus próprios aluguéis.
    - Retorna apenas os aluguéis vinculados ao PerfilCliente do usuário logado.
    """
    serializer_class = AluguelSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        """
        Retorna o queryset filtrado para o usuário autenticado:
        - Suporta swagger_fake_view para documentação (retorna QuerySet vazio).
        - Se usuário não autenticado ou sem PerfilCliente retorna QuerySet vazio.
        - Ordena por data_inicio descendente (mais recentes primeiro).
        """
        if getattr(self, 'swagger_fake_view', False):
            return Aluguel.objects.none()
        if not self.request.user.is_authenticated:
            return Aluguel.objects.none()
        try:
            # reverse one-to-one lookup: User -> PerfilCliente
            perfil_cliente = self.request.user.perfilcliente
            return Aluguel.objects.filter(perfil_cliente=perfil_cliente).order_by('-data_inicio')
        except PerfilCliente.DoesNotExist:
            # usuário autenticado mas sem perfil de cliente registrado
            return Aluguel.objects.none()