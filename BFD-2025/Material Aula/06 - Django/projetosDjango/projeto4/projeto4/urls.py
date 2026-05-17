from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from filmes.views import FilmeViewSet
from rest_framework.authtoken.views import obtain_auth_token

from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView, SpectacularRedocView # Importações do drf-spectacular

router = DefaultRouter()
router.register(r'filmes', FilmeViewSet)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include(router.urls)),
    path('api/token/', obtain_auth_token),  # autenticação via token
     # schema em JSON
    path('api/schema/', SpectacularAPIView.as_view(), name='schema'),

    # Swagger UI (GET livre, outros métodos exigem autenticação)
    path('api/docs/', SpectacularSwaggerView.as_view(url_name='schema'), name='swagger-ui'),

    # ReDoc opcional
    path('api/redoc/', SpectacularRedocView.as_view(url_name='schema'), name='redoc'),
]

