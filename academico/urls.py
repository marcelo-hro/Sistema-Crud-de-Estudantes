from django.urls import path
from academico import views


urlpatterns = [
    path('listar/curso/', views.listarCurso, name='curso_listar'),
    path('adicionar/curso/', views.AdicionarCurso, name='curso_criar'),
    path('editar/curso/<int:id>/', views.EditarCurso, name='curso_editar'),
    path('deletar/curso/<int:id>/', views.DeletarCurso, name='curso_deletar'),
    path('visualizar/curso/<int:id>/', views.VisualizarCurso, name='curso_visualizar'),

    path('listar/professor/', views.listarProfessor, name='professor_listar'),
    path('adicionar/professor/', views.AdicionarProfessor, name='professor_criar'),
    path('editar/professor/<int:id>/', views.EditarProfessor, name='professor_editar'),
    path('deletar/professor/<int:id>/', views.DeletarProfessor, name='professor_deletar'),
    path('visualizar/professor/<int:id>/', views.VisualizarProfessor, name='professor_visualizar'),

    path('listar/turma/', views.listarTurma, name='turma_listar'),
    path('adicionar/turma/', views.AdicionarTurma, name='turma_criar'),
    path('editar/turma/<int:id>/', views.EditarTurma, name='turma_editar'),
    path('deletar/turma/<int:id>/', views.DeletarTurma, name='turma_deletar'),
    path('visualizar/turma/<int:id>/', views.VisualizarTurma, name='turma_visualizar'),

    path('listar/disciplina/', views.listarDisciplina, name='disciplina_listar'),
    path('adicionar/disciplina/', views.adicionarDisciplina, name='disciplina_criar'),
    path('editar/disciplina/<int:id>/', views.editarDisciplina, name='disciplina_editar'),
    path('deletar/disciplina/<int:id>/', views.deletarDisciplina, name='disciplina_deletar'),
    path('visualizar/disciplina/<int:id>/', views.visualizarDisciplina, name='disciplina_visualizar'),

    path('listar/departamento/', views.listarDepartamento, name='departamento_listar'),
    path('adicionar/departamento/', views.adicionarDepartamento, name='departamento_criar'),
    path('editar/departamento/<int:id>/', views.editarDepartamento, name='departamento_editar'),
    path('deletar/departamento/<int:id>/', views.deletarDepartamento, name='departamento_deletar'),
    path('visualizar/departamento/<int:id>/', views.visualizarDepartamento, name='departamento_visualizar'),
]
