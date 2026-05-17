# projetos/views.py
from rest_framework import viewsets
from .models import Projeto
from .serializers import ProjetoSerializer
from usuarios.permissions import IsCoordinatorOrReadOnly

class ProjetoViewSet(viewsets.ModelViewSet):
    queryset = Projeto.objects.all()
    serializer_class = ProjetoSerializer
    permission_classes = [IsCoordinatorOrReadOnly]
