from rest_framework import serializers
from django.contrib.auth.models import User
from .models import Projeto, ParticipacaoProjeto, Equipe

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ["id", "username", "first_name", "last_name", "email"]

class ParticipacaoProjetoSerializer(serializers.ModelSerializer):
    usuario_info = UserSerializer(source="usuario", read_only=True)

    class Meta:
        model = ParticipacaoProjeto
        fields = ["id", "usuario", "usuario_info", "papel", "equipe"]

class EquipeSerializer(serializers.ModelSerializer):
    lider_info = UserSerializer(source="lider", read_only=True)
    participacoes = ParticipacaoProjetoSerializer(many=True, read_only=True)

    class Meta:
        model = Equipe
        fields = ["id", "nome", "descricao", "projeto", "lider", "lider_info", "participacoes"]

class ProjetoSerializer(serializers.ModelSerializer):
    participantes_ids = serializers.ListField(
        child=serializers.IntegerField(), write_only=True, required=False
    )
    participacoes = ParticipacaoProjetoSerializer(many=True, read_only=True)
    equipes = EquipeSerializer(many=True, read_only=True)

    class Meta:
        model = Projeto
        fields = [
            "id", "titulo", "descricao", "cliente", "status",
            "data_inicio", "data_fim_prevista",
            "participantes_ids", "participacoes", "equipes"
        ]

    def create(self, validated_data):
        participantes_ids = validated_data.pop("participantes_ids", [])
        projeto = super().create(validated_data)
        for uid in participantes_ids:
            ParticipacaoProjeto.objects.create(usuario_id=uid, projeto=projeto)
        return projeto
