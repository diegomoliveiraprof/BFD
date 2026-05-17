# core/admin.py
from django.contrib import admin
from .models import PerfilCliente, Carro, Aluguel
from rest_framework.authtoken.models import Token

admin.site.register(PerfilCliente)
admin.site.register(Carro)
admin.site.register(Aluguel)
admin.site.register(Token)

