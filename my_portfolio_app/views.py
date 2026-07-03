from django.shortcuts import render
from django.http import HttpResponse
from datetime import datetime

# Create your views here.
def home(request):
    date = datetime.now()
    h = int(date.strftime('%H'))
    
    msg = 'Good'
    
    if h < 12:
        msg += 'morning '
        
    elif h < 16:
        msg += 'afternoon'
        
    elif h < 21:
        msg += 'evening'
    
    else:
        msg += 'night'
        

# Inside your views.py home function
    context = {
    'greeting': msg,
    'projects': [
        {'title': 'Todo Web App', 'desc': 'A tracking application built using pure Django.', 'tech': 'Django, SQLite'},
        {'title': 'Task Manager Dashboard', 'desc': 'A management system featuring complex context loops.', 'tech': 'Python, HTML, CSS'},
    ]
}

    return render(request, 'home.html', context)


def about(request):
    context = {
        'name': 'Stella',
        'Bio': 'I am a passionate web developer with experience in Django, Python, and other technologies.'
    }
    return render(request, 'about.html', context)


def contact(request):
    context = {
        'email': 'iheuwachisom5@gmail.com',
        'github': 'https://github.com/Chisom-cell'
    }
    return render(request, 'contact.html', context)


def skills(request):
    context = {
        'my_skills': ['Python', 'Django', 'HTML', 'CSS', 'JavaScript', 'Git']
    }
    return render(request, 'skills.html', context)