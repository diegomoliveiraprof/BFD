# usuarios/views.py


class UsuarioViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = User.objects.all()

    def get_queryset(self):
        # Estudante só vê a si mesmo
        if self.request.user.groups.filter(name="Estudante").exists():
            return User.objects.filter(id=self.request.user.id)
        return super().get_queryset()
