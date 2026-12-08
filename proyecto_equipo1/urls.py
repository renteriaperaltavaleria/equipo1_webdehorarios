"""
URL configuration for proyecto_equipo1 project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from horarios_web import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.iniciosesion),
    path('iniciosesion/', views.iniciosesion, name='iniciosesion'),
    path('inicio/', views.pag_inicio),
    path('docentes/', views.pag_docentes),
    path('horarios/', views.horarios),
<<<<<<< HEAD
    path('notificaciones/', views.notificaciones),
=======
    path('alumnos/', views.pag_alumnos),

>>>>>>> d209b1a2a2ad0ecd992098b481276fc89a06d557

]
