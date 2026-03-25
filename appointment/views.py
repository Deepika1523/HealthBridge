from django.shortcuts import render
from django.http import HttpResponse
from django.urls import path, include
from appointment import admin

def home(request):
    return HttpResponse("Welcome to the Doctor Appointment System!")

# Create your views here.
