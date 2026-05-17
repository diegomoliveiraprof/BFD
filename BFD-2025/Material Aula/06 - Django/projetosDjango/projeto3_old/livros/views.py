from django_filters.rest_framework import DjangoFilterBackend

from rest_framework import generics
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework.views import APIView
from django.contrib.auth import logout
from django.shortcuts import redirect



from .models import Autor, Livro
from .permissions import IsAuthenticatedOrReadOnly
from .serializers import AutorSerializer, LivroSerializer


# View raiz da API — exibe links para os recursos disponíveis
class APIRootView(APIView):
    permission_classes = [AllowAny]

    def get(self, request, format=None):
        return Response({
            'livros': request.build_absolute_uri('livros/'),
        })


# View para listar todos os livros (GET) e criar novos (POST)
class LivroList(generics.ListCreateAPIView):
    queryset = Livro.objects.all()
    serializer_class = LivroSerializer
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['autor__nome', 'ano_publicacao', 'titulo']
    permission_classes = [IsAuthenticatedOrReadOnly]


# View para recuperar, atualizar ou excluir um livro específico
class LivroDetail(generics.RetrieveUpdateDestroyAPIView):
    queryset = Livro.objects.all()
    serializer_class = LivroSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]

def logout_view(request):
    logout(request)
    return redirect('/api/')
