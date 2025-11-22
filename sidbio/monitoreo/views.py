from django.shortcuts import render
from .models import Camion

def lista_camiones(request):
    camiones = Camion.objects.all()
    return render(request, "lista_camiones.html", {"camiones": camiones})

def emisiones_view(request):
    camiones = Camion.objects.all()

    total_diesel = sum(c.emisiones_diesel_estimadas() for c in camiones)
    total_ev = sum(c.emisiones_ev() for c in camiones)
    total_mitigado = sum(c.co2_mitigado() for c in camiones)

    return render(request, "emisiones.html", {
        "camiones": camiones,
        "total_diesel": total_diesel,
        "total_ev": total_ev,
        "total_mitigado": total_mitigado,
    })
    
