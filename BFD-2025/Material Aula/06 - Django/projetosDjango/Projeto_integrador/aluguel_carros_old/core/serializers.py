#core/serializers.py
from rest_framework import serializers
from django.contrib.auth.models import User
from .models import PerfilCliente, Carro, Aluguel

# Serializer para User
class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ["id", "username", "email", "first_name", "last_name"]

# PerfilCliente com dados do User
class PerfilClienteSerializer(serializers.ModelSerializer):
    # mostra dados completos do User no GET
    user = UserSerializer(read_only=True)
    # aceita ID do User no POST/PUT
    user_id = serializers.PrimaryKeyRelatedField(
        queryset=User.objects.all(),
        source="user",  # mapeia para o campo user do modelo
        write_only=True
    )

    class Meta:
        model = PerfilCliente
        fields = ["id", "user", "user_id", "cnh", "telefone", "endereco"]

# Carro
class CarroSerializer(serializers.ModelSerializer):
    class Meta:
        model = Carro
        fields = ["id", "modelo", "placa", "ano", "status"]

# Aluguel
class AluguelSerializer(serializers.ModelSerializer):
    # mostra objetos completos no GET
    perfil_cliente = PerfilClienteSerializer(read_only=True)
    carro = CarroSerializer(read_only=True)
    # aceita IDs no POST/PUT
    perfil_cliente_id = serializers.PrimaryKeyRelatedField(
        queryset=PerfilCliente.objects.all(),
        source="perfil_cliente",
        write_only=True
    )
    carro_id = serializers.PrimaryKeyRelatedField(
        queryset=Carro.objects.all(),
        source="carro",
        write_only=True
    )

    class Meta:
        model = Aluguel
        fields = [
            "id",
            "perfil_cliente", "perfil_cliente_id",
            "carro", "carro_id",
            "funcionario",
            "data_inicio", "data_fim", "valor"
        ]

