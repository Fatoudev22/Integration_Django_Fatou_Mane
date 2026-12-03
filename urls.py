from django.contrib import admin
from django.urls import path
from isep_inventory import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.liste_equipements, name='list'),
    path('add/', views.ajouter_equipement, name='create'),
    path('<int:id>/', views.detail_equipement, name='detail'),
    path('<int:id>/edit/', views.modifier_equipement, name='update'),
    path('<int:id>/delete/', views.supprimer_equipement, name='delete'),
    path('dashboard/', views.tableau_de_bord, name='dashboard'),
]