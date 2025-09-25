from django.shortcuts import render, redirect, get_object_or_404
from .forms import EstudianteForm
from .models import Estudiante

def registrar_estudiante(request):
    if request.method == 'POST':
        form = EstudianteForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('listar_estudiantes')
    else:
        form = EstudianteForm()
    return render(request, 'registro/registrar_estudiante.html', {'form': form})

def listar_estudiantes(request):
    estudiantes = Estudiante.objects.all()
    return render(request, 'registro/listar_estudiantes.html', {'estudiantes': estudiantes})

def eliminar_estudiante(request, pk):
    estudiante = get_object_or_404(Estudiante, pk=pk)
    estudiante.delete()
    return redirect('listar_estudiantes')