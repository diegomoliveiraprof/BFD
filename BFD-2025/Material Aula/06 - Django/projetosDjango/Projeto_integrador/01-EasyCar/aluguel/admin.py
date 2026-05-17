# aluguel/admin.py

from django.contrib import admin
from django.contrib.auth.models import Group, User
from rest_framework.authtoken.models import Token
from .models import PerfilCliente, Carro, Aluguel

# Registra modelos no admin do Django
admin.site.register(PerfilCliente)  # perfil do cliente (dados extras do User)
admin.site.register(Carro)          # carros disponíveis para aluguel
admin.site.register(Aluguel)        # registros de aluguéis
admin.site.register(Token)          # tokens de autenticação do DRF

