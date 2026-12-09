from django.urls import path, re_path

from . import views

urlpatterns = [
    # Partie IV - Function-Based Views
    re_path(r"^rendez-vous/(?P<status>en-attente|confirme|annule)/$", views.RdvParStatut, name='rdv_par_statut'),
    path('<int:patient_id>/<int:rdv_id>/', views.DetailRdv, name='detail_rdv'),

    # Partie V - CRUD AppointmentApp
    path('', views.ListRdv.as_view(), name='list_rdv'),
    path('detail/<int:pk>/', views.DetailRdvView.as_view(), name='detail_rdv_generic'),
    path('<int:patient_id>/nouveau/', views.PrendreRdv.as_view(), name='prendre_rdv'),
]
