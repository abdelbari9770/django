from django.contrib.auth import views as auth_views
from django.urls import path

from . import views

urlpatterns = [
    # Accueil & authentification
    path('', views.home, name='home'),
    path('register/', views.Register.as_view(), name='register'),
    path('login/', auth_views.LoginView.as_view(), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),

    # Bonjour & médecins
    path('bonjour/<str:classe>/', views.bonjour, name='bonjour'),
    path('medecins/fbv/', views.ListMedecin, name='list_medecin_fbv'),
    path('medecins/', views.ListMedecinView.as_view(), name='list_medecin'),
    path('medecins/<int:id>/', views.DetailMedecin, name='detail_medecin'),
    path('patients/', views.ListPatient.as_view(), name='list_patient'),

    # Rendez-vous du patient connecté
    path('mes-rdv/', views.MesRdv, name='mes_rdv'),
    path('mes-rdv/<int:pk>/', views.DetailRdv, name='detail_rdv'),
    path('mes-rdv/<int:pk>/modifier/', views.UpdateRdv.as_view(), name='update_rdv'),
    path('mes-rdv/<int:pk>/annuler/', views.AnnulerRdv, name='annuler_rdv'),
    path('mes-rdv/<int:pk>/supprimer/', views.DeleteRdv.as_view(), name='delete_rdv'),
]
