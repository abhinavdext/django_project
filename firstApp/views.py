from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse

def first_views(request):
    return HttpResponse('<h1> Responce of first views</h1>')

def second_views(request):
    return HttpResponse('<h1> Responce of second views </h1>')

def third_views(request):
    return HttpResponse('<h1> Responce of third views </h1>')
