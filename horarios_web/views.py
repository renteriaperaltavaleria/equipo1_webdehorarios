from django.shortcuts import render

# Create your views here.
def pag_inicio(request):
    return render(request, 'pag_inicio.html')

def pag_docentes(request):
    return render(request, 'pag_docentes.html')

def notificaciones(request):
    return render(request, 'notificaciones.html')





<<<<<<< HEAD
=======
def pag_alumnos(request):
    return render(request, 'pag_alumnos.html')

def iniciosesion(request):
    if request.method=="POST":
        nombre = request.POST.get("nombre")
        apellidop = request.POST.get("apellidop")
        apellidom = request.POST.get("apellidom")
        especialidad = request.POST.get("especialidad")
        semestre = request.POST.get("semestre")
>>>>>>> d209b1a2a2ad0ecd992098b481276fc89a06d557


