from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.

def captain(request):
    return HttpResponse('<h1>Rakith Patidhar is captain of rcb </h1>')

def viceCaptain(request):
    return HttpResponse('<h1>king kolhi is vicecaptain of rcb</h1>')
