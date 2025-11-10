from django.contrib import admin
from .models import HomeView, Program, Video, Speakers

models = [ HomeView, Program, Video, Speakers]

admin.site.register(models) 