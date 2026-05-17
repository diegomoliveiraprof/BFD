from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from projetos.views import ProjetoViewSet, EquipeViewSet, ParticipacaoProjetoViewSet
from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView, SpectacularRedocView
from rest_framework.authtoken.views import obtain_auth_token
from usuarios.views import UserViewSet

router = DefaultRouter()
router.register(r'projetos', ProjetoViewSet)
router.register(r'equipes', EquipeViewSet)
router.register(r'participacoes', ParticipacaoProjetoViewSet)
router.register(r'usuarios', UserViewSet) 

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include(router.urls)),
    path('api/schema/', SpectacularAPIView.as_view(), name='schema'),
    path('api/docs/', SpectacularSwaggerView.as_view(url_name='schema'), name='docs'),
    path('api/docs/redoc/', SpectacularRedocView.as_view(url_name='schema'), name='redoc'),
    path('api/token/', obtain_auth_token, name='api_token'),
]
