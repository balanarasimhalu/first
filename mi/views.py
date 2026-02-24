from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def captain(request):
    return HttpResponse('<h1>Rohit Sharma is captain of mi</h1>')

def viceCaptain(request):
    return HttpResponse('<h1>Hardik Pandya is viceCaptain of mi</h1>')