from django.shortcuts import render
from typing import Dict


def inicio(request):
    datos: Dict[str, str] = {
        "titulo": 'Pagina de inicio',
        "encabezado": "Bienvenido a mi pagina de inicio",
    } 
    return render(request, 'practica2/home.html', datos)