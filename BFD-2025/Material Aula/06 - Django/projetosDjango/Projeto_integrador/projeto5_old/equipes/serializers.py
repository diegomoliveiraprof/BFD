# equipes/serializers.py
from rest_framework import serializers
from django.contrib.auth.models import User
from .models import Equipe

class EquipeSerializer(serializers.ModelSerializer):
    membros = serializers.SlugRelatedField(
        many=True,
        slug_field="username",
        queryset=User.objects.filter(is_staff=False)
    )

    class Meta:
        model = Equipe
        fields = "__all__"
