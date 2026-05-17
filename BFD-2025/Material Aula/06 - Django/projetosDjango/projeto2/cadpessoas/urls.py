from rest_framework.routers import DefaultRouter
from .views import PessoasViewSet

router = DefaultRouter()
router.register('', PessoasViewSet)

urlpatterns = router.urls