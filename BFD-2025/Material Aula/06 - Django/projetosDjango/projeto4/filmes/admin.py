from django.contrib import admin
from .models import Filme
from rest_framework.authtoken.models import Token


@admin.register(Filme)
class FilmeAdmin(admin.ModelAdmin):
   list_display = ['titulo', 'diretor','ano']      
   search_fields = ['titulo','ano']
   list_filter = ['titulo', 'ano']


admin.site.register(Token)