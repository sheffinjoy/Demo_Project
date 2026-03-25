# Create your views here.
from django.http import HttpResponse
from django.shortcuts import render, redirect
from .forms import *
from .models import *

# Create your views here.
def home(request):
    if request.method == 'POST':
        form = Destination_form(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('success')
    else:
        form = Destination_form()
    return render(request, 'index.html', {'form' : form})

def success(request):
    return HttpResponse('successfully uploaded')

def display(request):
    destinations = Destination.objects.all()
    return render(request, 'display.html', {
        'destination_images': destinations
    })