from django.http import Http404
from django.shortcuts import get_object_or_404, render
from django.views.generic import CreateView, DetailView, ListView

from AccountApp.models import Patient

from .forms import AppointmentForm
from .models import Appointment

# Correspondance entre la valeur de l'URL et le statut du modèle
STATUTS_URL = {
    'en-attente': Appointment.Status.PENDING,
    'confirme': Appointment.Status.CONFIRMED,
    'annule': Appointment.Status.CANCELLED,
}


# ---------------------------------------------------------------------------
# Partie IV - Function-Based Views
# ---------------------------------------------------------------------------

def RdvParStatut(request, status):
    statut = STATUTS_URL[status]
    rdvs = Appointment.objects.filter(status=statut).select_related('doctor', 'patient')
    context = {'rdvs': rdvs, 'statut': statut.label}
    return render(request, 'AppointmentApp/rdv_par_statut.html', context)


def DetailRdv(request, patient_id, rdv_id):
    try:
        # 404 si le RDV n'existe pas ou s'il n'appartient pas à ce patient
        rdv = Appointment.objects.get(pk=rdv_id, patient_id=patient_id)
    except Appointment.DoesNotExist:
        raise Http404("Rendez-vous introuvable pour ce patient")
    return render(request, 'AppointmentApp/detail_rdv.html', {'rdv': rdv})


# ---------------------------------------------------------------------------
# Partie V - CRUD AppointmentApp
# ---------------------------------------------------------------------------

class ListRdv(ListView):
    model = Appointment
    template_name = 'AppointmentApp/list_rdv.html'
    context_object_name = 'rdvs'


class DetailRdvView(DetailView):
    model = Appointment
    template_name = 'AppointmentApp/detail_rdv.html'
    context_object_name = 'rdv'


class PrendreRdv(CreateView):
    model = Appointment
    form_class = AppointmentForm  # champs : doctor, appointment_date, reason
    template_name = 'AppointmentApp/prendre_rdv.html'

    def dispatch(self, request, *args, **kwargs):
        self.patient = get_object_or_404(Patient, pk=kwargs['patient_id'])
        return super().dispatch(request, *args, **kwargs)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['patient'] = self.patient
        return context

    def form_valid(self, form):
        # Le patient vient de l'URL, pas du formulaire
        form.instance.patient = self.patient
        form.instance.status = Appointment.Status.PENDING
        return super().form_valid(form)  # redirige vers get_absolute_url()
