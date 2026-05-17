#aluguel_carros/urls.py
from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from drf_spectacular.views import SpectacularAPIView, SpectacularRedocView, SpectacularSwaggerView
from rest_framework.authtoken.views import obtain_auth_token

from core.views import PerfilClienteViewSet, CarroViewSet, AluguelViewSet

router = DefaultRouter()
router.register(r'perfis-clientes', PerfilClienteViewSet, basename='perfilcliente')
router.register(r'carros', CarroViewSet, basename='carro')
router.register(r'alugueis', AluguelViewSet, basename='aluguel')

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include(router.urls)),  # todas as rotas da API
    path('api/schema/', SpectacularAPIView.as_view(), name='schema'),
    path('api/docs/', SpectacularSwaggerView.as_view(url_name='schema'), name='swagger'),
    path('api/docs/redoc/', SpectacularRedocView.as_view(url_name='schema'), name='redoc'),
    path('api/auth/token/', obtain_auth_token, name='obter-token'),
    
]
