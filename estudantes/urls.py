from django.urls import path
from estudantes import views

urlpatterns = [
    path("", views.listarEstudantes, name="estudante_listar"),
    path("adicionar", views.AdicionarEstudantes, name="estudante_criar"),
    path("editar/<int:id>", views.EditarEstudantes, name="estudante_editar"),
    path("deletar/<int:id>", views.DeletarEstudantes, name="estudante_deletar"),
    path("visualizar/<int:id>", views.VisualizarEstudantes, name="estudante_visualizar"),
]
