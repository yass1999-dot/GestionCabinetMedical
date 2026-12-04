from django.shortcuts import render
from django.http import HttpResponse
from .models import Doctor
# Create your views here.

def home(request):
    return HttpResponse('<h1>Bienvenue dans notre application de gestion de cabinet médicale</h1>') 

def doctorList(request):
    #fetch doctors from database
    doctorList=Doctor.objects.all()
    #render (request, template, context)
    return render(request, 'Account/doctor_list.html', {'doctors': doctorList})