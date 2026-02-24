from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.

def captain(request):
    return HttpResponse('<h1>Thala for a reason</h1>')

def viceCaptain(request):
    return HttpResponse('<h1>Suresh Raina is voice captain of csk </h1>')
