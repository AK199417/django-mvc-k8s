from django.shortcuts import render
from .models import Message

def home(request):
    messages = Message.objects.all()
    return render(request, 'main/home.html', {'messages': messages})