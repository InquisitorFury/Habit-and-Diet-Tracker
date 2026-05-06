from django.http import HttpResponse
from django.shortcuts import render
from tracker.models import *
# Create your views here.
def index(request):
    MyHabit = Habit.objects.first()

    return HttpResponse(f"Hello, world. You're at the tracker index. Current habit: {MyHabit.title}")   