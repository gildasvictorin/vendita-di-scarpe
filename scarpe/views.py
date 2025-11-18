from django.shortcuts import render
from .models import Scarpe

# Create your views here.
def scarpe(request):
    scarpe = Scarpe.objects.all()
    return render(request, 'scarpe/scarpe.html', {'scarpe': scarpe})


def contattaci(request):
    return render(request, 'scarpe/contattaci.html')




def acquista(request):
    return render(request, 'scarpe/acquista.html')