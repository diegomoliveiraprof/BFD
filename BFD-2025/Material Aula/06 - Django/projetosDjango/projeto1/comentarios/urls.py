from django.urls import path, include            # path para rotas simples, include para incluir outras rotas
from rest_framework.routers import DefaultRouter # router automático do DRF para ViewSets
from .views import salvar_comentario, ComentarioViewSet  # views: formulário web e ViewSet da API

# Cria um router e registra o ViewSet 'ComentarioViewSet'
# Isso gera rotas automáticas como:
# - /comentarios/        -> list/create
# - /comentarios/{pk}/   -> retrieve/update/destroy
router = DefaultRouter()
router.register(r'comentarios', ComentarioViewSet)  # registra o recurso 'comentarios' no router

urlpatterns = [
    # Rota raiz do app (URL: /):
    # - GET  -> exibe o formulário e lista de comentários (view salvar_comentario)
    # - POST -> envia o formulário e salva um novo comentário (a view faz PRG: redireciona após POST)
    path('', salvar_comentario, name='salvar_comentario'),

    # Inclui as rotas geradas pelo router do DRF.
    # As rotas do router ficam sob o mesmo prefixo raiz; por exemplo:
    # /comentarios/ -> endpoints da API para CRUD de Comentario
    path('', include(router.urls)),
]