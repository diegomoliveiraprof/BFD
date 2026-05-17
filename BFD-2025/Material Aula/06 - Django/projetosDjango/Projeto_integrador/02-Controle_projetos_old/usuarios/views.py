from django.contrib.auth.models import User
from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from projetos.models import Projeto, Equipe
from projetos.serializers import ProjetoSerializer
from projetos.serializers import UserSerializer, EquipeSerializer
from usuarios.permissions import IsProfessorOrAdmin

class UserViewSet(viewsets.ModelViewSet):
    queryset = User.objects.all()
    serializer_class = UserSerializer

    @action(detail=True, methods=["get"], url_path="projetos", permission_classes=[IsProfessorOrAdmin])
    def listar_projetos(self, request, pk=None):
        usuario = self.get_object()
        projetos = Projeto.objects.filter(participacoes__usuario=usuario).distinct()
        serializer = ProjetoSerializer(projetos, many=True)
        return Response(serializer.data)

    @action(detail=True, methods=["get"], url_path="equipes", permission_classes=[IsProfessorOrAdmin])
    def listar_equipes(self, request, pk=None):
        usuario = self.get_object()
        equipes = Equipe.objects.filter(participacoes__usuario=usuario).distinct()
        serializer = EquipeSerializer(equipes, many=True)
        return Response(serializer.data)