from rest_framework import serializers
from .models import Evento, Participante, Atividade

class ParticipanteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Participante
        fields = '__all__'

class AtividadeSerializer(serializers.ModelSerializer):
    class Meta:
        model = Atividade
        fields = '__all__'

class EventoSerializer(serializers.ModelSerializer):
    atividades = AtividadeSerializer(many=True, read_only=True)
    participantes = ParticipanteSerializer(many=True, read_only=True)

    class Meta:
        model = Evento
        fields = '__all__'
