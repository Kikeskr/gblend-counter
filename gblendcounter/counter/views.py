from django.shortcuts import render
import random

def home(request):
    return render(request, 'counter/home.html')

def result(request):
    if request.method == "POST":
        username = request.POST.get('username')
        count = random.randint(0, 500)  # simulate "Gblend" count
        return render(request, 'counter/result.html', {'username': username, 'count': count})
