from django.db.models import Count
from django.db.models.deletion import ProtectedError
from django.shortcuts import get_object_or_404, redirect, render

from academico.forms import CursoForm, DepartamentoForm, DisciplinaForm, ProfessorForm, TurmaForm
from academico.models import Curso, Departamento, Disciplina, Professor, Turma
from estudantes.models import Estudante


def _excluir(request, objeto, template, url_destino, contexto):
    erro = None
    if request.method == 'POST':
        try:
            objeto.delete()
            return redirect(url_destino)
        except ProtectedError:
            erro = 'Não é possível excluir este registro porque ele está vinculado a outros registros.'
    contexto['erro'] = erro
    return render(request, template, contexto)


def listarCurso(request):
    curso = Curso.objects.all()
    dicionario = {'registros': curso}

    return render(request, 'academico/listagem_curso.html', context=dicionario)


def AdicionarCurso(request):
    form = CursoForm(request.POST or None, request.FILES or None)
    if form.is_valid():
        form.save()
        return redirect('curso_listar')

    return render(request, 'academico/adicionar_curso.html', {'form': form})


def EditarCurso(request, id=None):
    curso = get_object_or_404(Curso, pk=id)
    form = CursoForm(request.POST or None, request.FILES or None, instance=curso)
    if form.is_valid():
        form.save()
        return redirect('curso_listar')

    return render(request, 'academico/editar_curso.html', {'form': form})


def DeletarCurso(request, id=None):
    curso = get_object_or_404(Curso, pk=id)
    return _excluir(
        request, curso, 'academico/deletar_curso.html', 'curso_listar', {'curso': curso}
    )


def VisualizarCurso(request, id=None):
    curso = get_object_or_404(Curso, pk=id)
    return render(request, 'academico/visualizar_curso.html', {'curso': curso})


def listarProfessor(request):
    professor = Professor.objects.all()
    dicionario = {'registros': professor}

    return render(request, 'academico/listagem_professor.html', context=dicionario)


def AdicionarProfessor(request):
    form = ProfessorForm(request.POST or None, request.FILES or None)
    if form.is_valid():
        form.save()
        return redirect('professor_listar')

    return render(request, 'academico/adicionar_professor.html', {'form': form})


def EditarProfessor(request, id=None):
    professor = get_object_or_404(Professor, pk=id)
    form = ProfessorForm(request.POST or None, request.FILES or None, instance=professor)
    if form.is_valid():
        form.save()
        return redirect('professor_listar')

    return render(request, 'academico/editar_professor.html', {'form': form})


def DeletarProfessor(request, id=None):
    professor = get_object_or_404(Professor, pk=id)
    return _excluir(
        request, professor, 'academico/deletar_professor.html', 'professor_listar',
        {'professor': professor}
    )


def VisualizarProfessor(request, id=None):
    professor = get_object_or_404(Professor, pk=id)
    return render(request, 'academico/visualizar_professor.html', {'professor': professor})


def listarTurma(request):
    turma = Turma.objects.all()
    dicionario = {'registros': turma}

    return render(request, 'academico/listagem_turma.html', context=dicionario)


def AdicionarTurma(request):
    form = TurmaForm(request.POST or None, request.FILES or None)
    if form.is_valid():
        form.save()
        return redirect('turma_listar')

    return render(request, 'academico/adicionar_turma.html', {'form': form})


def EditarTurma(request, id=None):
    turma = get_object_or_404(Turma, pk=id)
    form = TurmaForm(request.POST or None, request.FILES or None, instance=turma)
    if form.is_valid():
        form.save()
        return redirect('turma_listar')

    return render(request, 'academico/editar_turma.html', {'form': form})


def DeletarTurma(request, id=None):
    turma = get_object_or_404(Turma, pk=id)
    return _excluir(
        request, turma, 'academico/deletar_turma.html', 'turma_listar', {'turma': turma}
    )


def VisualizarTurma(request, id=None):
    turma = get_object_or_404(Turma, pk=id)
    return render(request, 'academico/visualizar_turma.html', {'turma': turma})


def listarDisciplina(request):
    disciplina = Disciplina.objects.all()
    dicionario = {'registros': disciplina}

    return render(request, 'academico/listagem_disciplina.html', context=dicionario)


def adicionarDisciplina(request):
    form = DisciplinaForm(request.POST or None, request.FILES or None)
    if form.is_valid():
        form.save()
        return redirect('disciplina_listar')

    return render(request, 'academico/adicionar_disciplina.html', {'form': form})


def editarDisciplina(request, id=None):
    disciplina = get_object_or_404(Disciplina, pk=id)
    form = DisciplinaForm(request.POST or None, request.FILES or None, instance=disciplina)
    if form.is_valid():
        form.save()
        return redirect('disciplina_listar')

    return render(request, 'academico/editar_disciplina.html', {'form': form})


def deletarDisciplina(request, id=None):
    disciplina = get_object_or_404(Disciplina, pk=id)
    return _excluir(
        request, disciplina, 'academico/deletar_disciplina.html', 'disciplina_listar',
        {'disciplina': disciplina}
    )


def visualizarDisciplina(request, id=None):
    disciplina = get_object_or_404(Disciplina, pk=id)
    return render(request, 'academico/visualizar_disciplina.html', {'disciplina': disciplina})


def listarDepartamento(request):
    departamento = Departamento.objects.all()
    dicionario = {'registros': departamento}

    return render(request, 'academico/listagem_departamento.html', context=dicionario)


def adicionarDepartamento(request):
    form = DepartamentoForm(request.POST or None, request.FILES or None)
    if form.is_valid():
        form.save()
        return redirect('departamento_listar')

    return render(request, 'academico/adicionar_departamento.html', {'form': form})


def editarDepartamento(request, id=None):
    departamento = get_object_or_404(Departamento, pk=id)
    form = DepartamentoForm(request.POST or None, request.FILES or None, instance=departamento)
    if form.is_valid():
        form.save()
        return redirect('departamento_listar')

    return render(request, 'academico/editar_departamento.html', {'form': form})


def deletarDepartamento(request, id=None):
    departamento = get_object_or_404(Departamento, pk=id)
    return _excluir(
        request, departamento, 'academico/deletar_departamento.html', 'departamento_listar',
        {'departamento': departamento}
    )


def visualizarDepartamento(request, id=None):
    departamento = get_object_or_404(Departamento, pk=id)
    return render(
        request, 'academico/visualizar_departamento.html', {'departamento': departamento}
    )


def dashboard(request):
    dicionario = {
        'total_estudantes': Estudante.objects.count(),
        'total_professores': Professor.objects.count(),
        'total_cursos': Curso.objects.count(),
        'total_disciplinas': Disciplina.objects.count(),
        'ultimos_professores': Professor.objects.order_by('-id')[:5],
        'professores_com_disciplinas': Professor.objects.annotate(
            num_disciplinas=Count('disciplina')
        ).order_by('-num_disciplinas', 'nome')[:5],
    }
    return render(request, 'dashboard.html', dicionario)
