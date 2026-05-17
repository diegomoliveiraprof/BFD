#projetos/admin.py
from django.contrib import admin
from django.contrib import admin
from projetos.models import Projeto, ParticipacaoProjeto
from equipes.models import Equipe
from rest_framework.authtoken.models import Token
# Register your models here.


admin.site.register(Projeto)
admin.site.register(ParticipacaoProjeto)
admin.site.register(Equipe)
admin.site.register(Token)
