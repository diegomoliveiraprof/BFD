from django.contrib import admin
from .models import Autor, Livro
from rest_framework.authtoken.models import Token

admin.site.register(Autor)
admin.site.register(Livro)
admin.site.register(Token)
