from django.urls import path
from . import views

urlpatterns = [
    path("camiones/", views.lista_camiones, name="lista_camiones"),
    path("emisiones/", views.emisiones_view, name="emisiones"),
]
