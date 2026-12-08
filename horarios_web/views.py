from django.shortcuts import render, redirect

# Create your views here.
def pag_inicio(request):
    return render(request, 'pag_inicio.html')

def pag_docentes(request):
    return render(request, 'pag_docentes.html')

def notificaciones(request):
    return render(request, 'notificaciones.html')

def horarios(request):
    return render(request, 'horarios.html')

def pag_alumnos(request):
    return render(request, 'pag_alumnos.html')

def iniciosesion(request):
    if request.method=="POST":
        nombre = request.POST.get("nombre")
        apellidop = request.POST.get("apellidop")
        apellidom = request.POST.get("apellidom")
        especialidad = request.POST.get("especialidad")
        semestre = request.POST.get("semestre")

        print("Tus datos registrados son: ")
        print("Nombre: ", nombre)
        print("Apellido Paterno: ", apellidop)
        print("Apellido Materno:", apellidom)
        print("Especialidad: ", especialidad)
        print("Semestre: ", semestre)

        return redirect('/inicio/')
    return render(request, 'iniciosesion.html')


