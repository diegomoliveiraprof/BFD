# aluguel/serializers.py

from rest_framework import serializers
from .models import PerfilCliente, Carro, Aluguel
from django.contrib.auth.models import User

# Serializa campos básicos do User (usado aninhado).
class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ('id', 'username', 'email', 'first_name', 'last_name')
        extra_kwargs = {'password': {'write_only': True, 'required': False}}  # senha só escrita

# Serializa o perfil do cliente e cria o User associado.
class PerfilClienteSerializer(serializers.ModelSerializer):
    user = UserSerializer()  # User aninhado

    class Meta:
        model = PerfilCliente
        fields = ('user', 'cnh', 'telefone', 'endereco')

    def create(self, validated_data):
        user_data = validated_data.pop('user')
        user = User.objects.create_user(**user_data)  # cria User com hashing correto
        perfil_cliente = PerfilCliente.objects.create(user=user, **validated_data)
        return perfil_cliente

# Serializa o modelo Carro (todos os campos).
class CarroSerializer(serializers.ModelSerializer):
    class Meta:
        model = Carro
        fields = '__all__'

# Serializa aluguéis; mostra também o nome do funcionário (somente leitura).
class AluguelSerializer(serializers.ModelSerializer):
    funcionario_username = serializers.ReadOnlyField(source='funcionario.username')

    class Meta:
        model = Aluguel
        fields = ('id', 'perfil_cliente', 'carro', 'funcionario', 'funcionario_username', 'data_inicio', 'data_fim', 'valor')
        read_only_fields = ('funcionario',)  # preenchido pela view (ex.: request.user)

   