from django.urls import path

from . import views

urlpatterns = [
    # Partie IV - Function-Based Views
    path('bonjour/<str:classe>/', views.bonjour, name='bonjour'),
    path('medecins/fbv/', views.ListMedecin, name='list_medecin_fbv'),
    path('medecins/<int:id>/', views.DetailMedecin, name='detail_medecin'),

    # Partie V - Vues génériques
    path('medecins/', views.ListMedecinView.as_view(), name='list_medecin'),
    path('patients/', views.ListPatient.as_view(), name='list_patient'),
    path('patients/<int:patient_id>/rdv/', views.MesRdv, name='mes_rdv'),
    path('patients/<int:patient_id>/rdv/<int:pk>/modifier/', views.UpdateRdv.as_view(), name='update_rdv'),
    path('patients/<int:patient_id>/rdv/<int:pk>/annuler/', views.AnnulerRdv, name='annuler_rdv'),
    path('patients/<int:patient_id>/rdv/<int:pk>/supprimer/', views.DeleteRdv.as_view(), name='delete_rdv'),
]
