from django.urls import path, re_path

from . import views

urlpatterns = [
    path('', views.ListRdv.as_view(), name='list_rdv'),
    re_path(r"^rendez-vous/(?P<status>en-attente|confirme|annule)/$", views.RdvParStatut, name='rdv_par_statut'),
    path('detail/<int:pk>/', views.DetailRdvView.as_view(), name='detail_rdv_generic'),
    path('nouveau/', views.PrendreRdv.as_view(), name='prendre_rdv'),
]
