from django.shortcuts import render
from django.views.generic import TemplateView

# Create your views here.
def home(request):
    return render(request, 'home/home.html')

# Vista para la página listado
def listado(request):
    return render(request, 'home/listado.html')
