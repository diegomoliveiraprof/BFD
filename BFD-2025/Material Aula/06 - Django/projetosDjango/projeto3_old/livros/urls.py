from django.urls import path
from .views import LivroList, LivroDetail, APIRootView


urlpatterns = [
    path('', APIRootView.as_view(), name='api-root'),  # ← agora /api/ tem uma view
    path('livros/', LivroList.as_view(), name='livros'),
    path('livros/<int:pk>/', LivroDetail.as_view(), name='livro-detail'),
]

