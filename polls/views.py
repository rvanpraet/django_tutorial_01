from django.shortcuts import render
from django.http import HttpResponse

def index(request):
    '''View function for the polls index page.'''
    return HttpResponse("Hello, world. You're at the polls index.")