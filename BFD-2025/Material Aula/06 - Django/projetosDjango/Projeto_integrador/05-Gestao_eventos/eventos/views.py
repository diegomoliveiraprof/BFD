from rest_framework import viewsets
from .models import Evento, Participante, Atividade
from .serializers import EventoSerializer, ParticipanteSerializer, AtividadeSerializer
from rest_framework.permissions import IsAuthenticatedOrReadOnly

class EventoViewSet(viewsets.ModelViewSet):
    queryset = Evento.objects.all()
    serializer_class = EventoSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]

class ParticipanteViewSet(viewsets.ModelViewSet):
    queryset = Participante.objects.all()
    serializer_class = ParticipanteSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]

class AtividadeViewSet(viewsets.ModelViewSet):
    queryset = Atividade.objects.all()
    serializer_class = AtividadeSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]
