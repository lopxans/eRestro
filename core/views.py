from django.shortcuts import render, redirect

def home(request):
    return render(request, 'core/home.html')

def about(request):
    return render(request, 'core/about.html')

def services(request):
    return render(request, 'core/services.html')

def allergy(request):
    return render(request, 'core/allergy.html')

