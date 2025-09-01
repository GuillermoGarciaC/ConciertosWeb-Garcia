from django.shortcuts import render
from .models import Concierto

def lista_conciertos(request):
    conciertos = Concierto.objects.all()
    return render(request, "conciertos/lista.html", {"conciertos": conciertos})

from django.shortcuts import render, redirect
from .forms import ConciertoForm

def crear_concierto(request):
    if request.method == "POST":
        form = ConciertoForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('lista_conciertos')
    else:
        form = ConciertoForm()
    return render(request, 'conciertos/crear.html', {'form': form})
