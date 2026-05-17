from django.contrib import admin  # interface administrativa do Django
from rest_framework.authtoken.models import Token


# Registramos modelos para que apareçam no Django Admin.
# Aqui registramos o modelo Token do rest_framework.authtoken para permitir
# visualizar/administrar tokens de autenticação pela interface administrativa.

admin.site.register(Token)  # registra o modelo Token no admin