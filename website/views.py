from django.shortcuts import render
from .models import HomeView, Program, Speakers

def home(request):
    intro = HomeView.objects.first()
    program  = Program.objects.all()
    speaker = Speakers.objects.all()
    
    return render(request, 'index.html', {
         "intro": intro,
         "program": program, 
         "speaker": speaker
                     })

def intro_section(request): 

	intro = HomeView.objects.all()

	return render(request, 'index.html', {"intro": intro})
