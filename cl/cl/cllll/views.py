from django.shortcuts import render

def home(request):
    return render(request, 'home.html')


def technologies(request):
    return render(request, 'technologies.html')


def contact(request):
    return render(request, 'contact.html')
