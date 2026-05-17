from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.contrib.auth.models import User
from .models import PerfilCliente, Carro, Aluguel
from .serializers import PerfilClienteSerializer, CarroSerializer, AluguelSerializer

# PerfilCliente
class PerfilClienteViewSet(viewsets.ModelViewSet):
    queryset = PerfilCliente.objects.all()
    serializer_class = PerfilClienteSerializer
    permission_classes = [IsAuthenticated]

    @action(detail=True, methods=["get"], url_path="alugueis")
    def listar_alugueis(self, request, pk=None):
        """
        Lista todos os alugueis de um cliente específico.
        Apenas funcionários podem acessar.
        """
        user = request.user
        if not user.groups.filter(name="Funcionarios").exists():
            return Response(
                {"erro": "Apenas funcionários podem acessar esta rota."},
                status=status.HTTP_403_FORBIDDEN
            )

        perfil = self.get_object()
        alugueis = Aluguel.objects.filter(perfil_cliente=perfil)
        serializer = AluguelSerializer(alugueis, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    @action(detail=False, methods=["get"], url_path="me/alugueis")
    def meus_alugueis(self, request):
        """
        Lista apenas os alugueis do cliente autenticado.
        Exclusivo para usuários no grupo 'Clientes'.
        """
        user = request.user
        if not user.groups.filter(name="Clientes").exists():
            return Response(
                {"erro": "Apenas clientes podem acessar esta rota."},
                status=status.HTTP_403_FORBIDDEN
            )

        try:
            perfil = PerfilCliente.objects.get(user=user)
        except PerfilCliente.DoesNotExist:
            return Response(
                {"erro": "Perfil de cliente não encontrado."},
                status=status.HTTP_404_NOT_FOUND
            )

        alugueis = Aluguel.objects.filter(perfil_cliente=perfil)
        serializer = AluguelSerializer(alugueis, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)


# Carro
class CarroViewSet(viewsets.ModelViewSet):
    queryset = Carro.objects.all()
    serializer_class = CarroSerializer
    permission_classes = [IsAuthenticated]

    @action(detail=False, methods=["get"], url_path="disponiveis")
    def listar_disponiveis(self, request):
        """
        Lista apenas os carros disponíveis.
        Clientes só podem acessar esta rota.
        Funcionários podem acessar todos os carros pelo CRUD padrão.
        """
        user = request.user
        if not user.groups.filter(name="Clientes").exists():
            return Response(
                {"erro": "Apenas clientes podem acessar esta rota."},
                status=status.HTTP_403_FORBIDDEN
            )

        carros = Carro.objects.filter(status="disponível")
        serializer = CarroSerializer(carros, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)


# Aluguel
class AluguelViewSet(viewsets.ModelViewSet):
    queryset = Aluguel.objects.all()
    serializer_class = AluguelSerializer
    permission_classes = [IsAuthenticated]

    def create(self, request, *args, **kwargs):
        """
        Sobrescreve create para validar se o carro está disponível.
        """
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        try:
            self.perform_create(serializer)
        except Exception as e:
            return Response({"erro": str(e)}, status=status.HTTP_400_BAD_REQUEST)
        headers = self.get_success_headers(serializer.data)
        return Response(serializer.data, status=status.HTTP_201_CREATED, headers=headers)

    @action(detail=False, methods=["get"], url_path="meus")
    def meus_alugueis(self, request):
        """
        Lista apenas os alugueis do cliente autenticado.
        Exclusivo para usuários no grupo 'Clientes'.
        """
        user = request.user
        if not user.groups.filter(name="Clientes").exists():
            return Response(
                {"erro": "Apenas clientes podem acessar esta rota."},
                status=status.HTTP_403_FORBIDDEN
            )

        try:
            perfil = PerfilCliente.objects.get(user=user)
        except PerfilCliente.DoesNotExist:
            return Response(
                {"erro": "Perfil de cliente não encontrado."},
                status=status.HTTP_404_NOT_FOUND
            )

        alugueis = Aluguel.objects.filter(perfil_cliente=perfil)
        serializer = AluguelSerializer(alugueis, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    @action(detail=True, methods=["post"])
    def devolver(self, request, pk=None):
        """
        Rota customizada para devolver o carro.
        Exemplo: POST /api/alugueis/{id}/devolver/
        """
        aluguel = self.get_object()
        carro = aluguel.carro

        if carro.status != "alugado":
            return Response(
                {"erro": "Este carro não está marcado como alugado."},
                status=status.HTTP_400_BAD_REQUEST
            )

        aluguel.devolver()
        return Response(
            {"mensagem": f"Carro {carro.modelo} ({carro.placa}) devolvido com sucesso."},
            status=status.HTTP_200_OK
        )

    @action(detail=True, methods=["get"], url_path="funcionario-alugueis")
    def alugueis_funcionario(self, request, pk=None):
        """
        Lista todos os alugueis registrados por um funcionário específico.
        Apenas funcionários autenticados podem acessar.
        """
        user = request.user
        if not user.groups.filter(name="Funcionarios").exists():
            return Response(
                {"erro": "Apenas funcionários podem acessar esta rota."},
                status=status.HTTP_403_FORBIDDEN
            )

        try:
            funcionario = User.objects.get(pk=pk)
        except User.DoesNotExist:
            return Response(
                {"erro": "Funcionário não encontrado."},
                status=status.HTTP_404_NOT_FOUND
            )

        alugueis = Aluguel.objects.filter(funcionario=funcionario)
        serializer = AluguelSerializer(alugueis, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)
