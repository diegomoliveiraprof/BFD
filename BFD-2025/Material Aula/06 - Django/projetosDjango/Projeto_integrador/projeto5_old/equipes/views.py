# equipes/views.py
from rest_framework import viewsets
from .models import Equipe
from .serializers import EquipeSerializer
from usuarios.permissions import IsCoordinatorOrReadOnly    

class EquipeViewSet(viewsets.ModelViewSet):
    queryset = Equipe.objects.all()
    serializer_class = EquipeSerializer
    permission_classes = [IsCoordinatorOrReadOnly]

    
