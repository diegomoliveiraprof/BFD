from django.contrib import admin
from .models import Evento, Participante, Atividade
from rest_framework.authtoken.models import Token

admin.site.register(Evento)
admin.site.register(Participante)
admin.site.register(Atividade)
admin.site.register(Token)