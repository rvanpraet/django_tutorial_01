from django.shortcuts import render
from django.http import HttpResponse

def index(request):
    '''HTTP response for the polls index page.'''

    return HttpResponse("Hello, world. You're at the polls index.")