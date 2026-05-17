# projetos/views.py
from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import Projeto, Equipe, ParticipacaoProjeto
from .serializers import ProjetoSerializer, EquipeSerializer, ParticipacaoProjetoSerializer
from usuarios.permissions import IsCoordinatorOrReadOnly

class ProjetoViewSet(viewsets.ModelViewSet):
    queryset = Projeto.objects.all()
    serializer_class = ProjetoSerializer
    permission_classes = [IsCoordinatorOrReadOnly]

    def get_queryset(self):
        user = self.request.user
        # Coordenador e Professor veem todos os projetos
        if user.is_staff or user.groups.filter(name="Coordenador").exists() or user.groups.filter(name="Professor").exists():
            return Projeto.objects.all()
        # Estudante vê apenas projetos em que participa
        elif user.groups.filter(name="Estudante").exists():
            return Projeto.objects.filter(participacoes__usuario=user).distinct()
        # Não autenticado não vê nada
        return Projeto.objects.none()

    @action(detail=True, methods=["get"], url_path="equipes")
    def listar_equipes(self, request, pk=None):
        projeto = self.get_object()
        equipes = projeto.equipes.all()  # usa o related_name definido no model
        serializer = EquipeSerializer(equipes, many=True)
        return Response(serializer.data)

class EquipeViewSet(viewsets.ModelViewSet):
    queryset = Equipe.objects.all()
    serializer_class = EquipeSerializer
    permission_classes = [IsCoordinatorOrReadOnly]

    def get_queryset(self):
        user = self.request.user
        # Coordenador e Professor veem todas as equipes
        if user.is_staff or user.groups.filter(name="Coordenador").exists() or user.groups.filter(name="Professor").exists():
            return Equipe.objects.all()
        # Estudante vê apenas equipes em que participa
        elif user.groups.filter(name="Estudante").exists():
            return Equipe.objects.filter(participacoes__usuario=user).distinct()
        return Equipe.objects.none()


class ParticipacaoProjetoViewSet(viewsets.ModelViewSet):
    queryset = ParticipacaoProjeto.objects.all()
    serializer_class = ParticipacaoProjetoSerializer
    permission_classes = [IsCoordinatorOrReadOnly]

    def get_queryset(self):
        user = self.request.user
        # Coordenador e Professor veem todas as participações
        if user.is_staff or user.groups.filter(name="Coordenador").exists() or user.groups.filter(name="Professor").exists():
            return ParticipacaoProjeto.objects.all()
        # Estudante vê apenas suas próprias participações
        elif user.groups.filter(name="Estudante").exists():
            return ParticipacaoProjeto.objects.filter(usuario=user)
        return ParticipacaoProjeto.objects.none()
