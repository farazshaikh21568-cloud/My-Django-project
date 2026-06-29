from django.shortcuts import render

peoples = [
    {'name': 'John', 'age': 25, 'city': 'New York'},
    {'name': 'Jane', 'age': 30, 'city': 'Los Angeles'},
    {'name': 'Mike', 'age': 35, 'city': 'Chicago'},
    {'name': 'Emily', 'age': 28, 'city': 'Houston'},
]

text = "This is a simple Django application."

def home(request):

    return render(request, 'index.html', {
        'peoples': peoples,
        'text': text,
        'page': 'Django 2026 tutorial'
    })

def about(request):
    context ={'page':'about'}
    return render(request, 'about.html', {
        'peoples': peoples,
        'text': text,
        'context': context
    })

def contact(request):
    context ={'page':'contact'}
    return render(request, 'contact.html', {
        'peoples': peoples,
        'text': text,
        'context': context
    })