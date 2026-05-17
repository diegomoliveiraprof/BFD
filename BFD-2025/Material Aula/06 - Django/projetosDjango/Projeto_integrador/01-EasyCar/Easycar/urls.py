# EasyCar/urls.py

from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from rest_framework.authtoken.views import obtain_auth_token
from drf_spectacular.views import SpectacularAPIView, SpectacularRedocView, SpectacularSwaggerView
from aluguel.views import UserViewSet, PerfilClienteViewSet, CarroViewSet, AluguelViewSet, MeAlugueisViewSet

# router padrão do DRF para registrar viewsets
router = DefaultRouter()
router.register(r'users', UserViewSet, basename='user')           # endpoints para usuários
router.register(r'perfis-clientes', PerfilClienteViewSet)         # CRUD perfis de cliente
router.register(r'carros', CarroViewSet)                          # CRUD carros
router.register(r'alugueis', AluguelViewSet)                      # CRUD aluguéis
router.register(r'me/alugueis', MeAlugueisViewSet, basename='me-alugueis')  # meus aluguéis (cliente)

# URLs principais da aplicação
urlpatterns = [
    path('admin/', admin.site.urls),                              # painel admin
    path('api/', include(router.urls)),                           # API gerada pelo router
    path('api/auth/token/', obtain_auth_token, name='api_token_auth'),  # token auth
    path('api-auth/', include('rest_framework.urls')),            # login browsable API
    path('api/schema/', SpectacularAPIView.as_view(), name='schema'),   # schema OpenAPI
    path('api/docs/', SpectacularSwaggerView.as_view(url_name='schema'), name='swagger-ui'),  # Swagger UI
    path('api/docs/redoc/', SpectacularRedocView.as_view(url_name='schema'), name='redoc'),   # Redoc
]