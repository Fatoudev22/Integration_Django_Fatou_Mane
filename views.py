from django.shortcuts import render
from .models import Equipement, Etudiant

def liste_equipements(request):
    equipements = Equipement.objects.all()
    return render(request, 'inventory/liste_equipements.html', {'equipements': equipements})

def liste_etudiants(request):
    etudiants = Etudiant.objects.all()
    return render(request, 'inventory/liste_etudiants.html', {'etudiants': etudiants})

def tableau_de_bord(request):
    context = {
        'total': Equipement.objects.count(),
        'disponibles': Equipement.objects.filter(etat='Disponible').count(),
        'en_panne': Equipement.objects.filter(etat='En panne').count(),
        'en_maintenance': Equipement.objects.filter(etat='En maintenance').count(),
    }
    return render(request, 'inventory/dashboard.html', context)