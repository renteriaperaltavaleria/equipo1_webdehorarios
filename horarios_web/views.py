from django.shortcuts import render

# Create your views here.
def pag_inicio(request):
    return render(request, 'pag_inicio.html')

def pag_docentes(request):
    return render(request, 'pag_docentes.html')

def notificaciones(request):
    return render(request, 'notificaciones.html')







