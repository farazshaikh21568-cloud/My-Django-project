from django.shortcuts import render, redirect
from .models import Receipe

def receipes(request):
    if request.method == 'POST':
        receipe_name = request.POST.get('recipe_name')
        description = request.POST.get('description')
        receipe_image = request.FILES.get('recipe_image')

        Receipe.objects.create(
            receipe_name=receipe_name,
            description=description,
            receipe_image=receipe_image
        )

        return redirect('receipes')

    recipes = Receipe.objects.all()

    return render(request, 'receipes.html', {'recipes': recipes})
