from django.shortcuts import render

def inicio(request):
    return render(request, 'core/pruebas.html')

def pruebas(request):
    return render(request, 'core/templates.html')
