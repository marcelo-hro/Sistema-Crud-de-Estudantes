from django.shortcuts import get_object_or_404, redirect, render

from estudantes.forms import EstudanteForm
from estudantes.models import Estudante


def listarEstudantes(request):
    estudantes = Estudante.objects.all()
    dicionario = {'registros': estudantes}

    return render(request, 'estudantes/listagem.html', context=dicionario)


def AdicionarEstudantes(request):
    form = EstudanteForm(request.POST or None, request.FILES or None)
    if form.is_valid():
        form.save()
        return redirect('estudante_listar')

    return render(request, 'estudantes/adicionar.html', {'form': form})


def EditarEstudantes(request, id=None):
    estudante = get_object_or_404(Estudante, pk=id)
    form = EstudanteForm(request.POST or None, request.FILES or None, instance=estudante)
    if form.is_valid():
        form.save()
        return redirect('estudante_listar')

    return render(request, 'estudantes/editar.html', {'form': form})


def DeletarEstudantes(request, id=None):
    estudante = get_object_or_404(Estudante, pk=id)
    if request.method == 'POST':
        estudante.delete()
        return redirect('estudante_listar')
    return render(request, 'estudantes/deletar.html', {'estudante': estudante})


def VisualizarEstudantes(request, id=None):
    estudante = get_object_or_404(Estudante, pk=id)
    return render(request, 'estudantes/visualizar.html', {'estudante': estudante})
