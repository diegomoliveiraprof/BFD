from rest_framework import serializers
from django.contrib.auth.models import User
from .models import Projeto, Equipe, ParticipacaoProjeto



# Serializer para o usuário (informações básicas)
class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ["id", "username", "first_name", "last_name", "email"]


# Serializer para Participação em Projeto
class ParticipacaoProjetoSerializer(serializers.ModelSerializer):
    usuario = serializers.PrimaryKeyRelatedField(queryset=User.objects.all())
    equipe = serializers.PrimaryKeyRelatedField(
        queryset=Equipe.objects.all(),
        allow_null=True,
        required=False,
        help_text="Equipe vinculada à participação. Se informada, o projeto será herdado automaticamente."
    )
    usuario_info = UserSerializer(source="usuario", read_only=True)

    class Meta:
        model = ParticipacaoProjeto
        fields = ["id", "usuario", "usuario_info", "projeto", "equipe", "papel"]
        extra_kwargs = {
            "papel": {"required": False, "help_text": "Função do usuário no projeto/equipe (opcional)."},
            "projeto": {"required": False, "help_text": "Pode ser omitido se equipe for informada."}
        }

    def create(self, validated_data):
        # Se não foi informado projeto, mas há equipe vinculada, herda o projeto da equipe
        equipe = validated_data.get("equipe")
        if equipe and "projeto" not in validated_data:
            validated_data["projeto"] = equipe.projeto
        return super().create(validated_data)


# Serializer para Equipe
class EquipeSerializer(serializers.ModelSerializer):
    projeto = serializers.PrimaryKeyRelatedField(queryset=Projeto.objects.all())
    lider = UserSerializer(read_only=True)  # mostra detalhes do líder
    lider_id = serializers.PrimaryKeyRelatedField(
        queryset=User.objects.all(),
        source="lider",
        write_only=True,
        required=False,
        allow_null=True
    )
    participacoes = ParticipacaoProjetoSerializer(many=True, read_only=True)

    class Meta:
        model = Equipe
        fields = ["id", "nome", "descricao", "projeto", "lider", "lider_id", "participacoes"]


# Serializer para Projeto
class ProjetoSerializer(serializers.ModelSerializer):

    equipes = EquipeSerializer(many=True, read_only=True)  # inclui equipes com líder

    class Meta:
        model = Projeto
        fields = [
            "id",
            "titulo",
            "descricao",
            "cliente",
            "status",
            "data_inicio",
            "data_fim_prevista",
            "equipes"
        ]

