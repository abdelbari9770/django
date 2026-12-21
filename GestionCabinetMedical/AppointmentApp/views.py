from django.shortcuts import render
from django.urls import reverse_lazy
from django.views.generic import CreateView, DetailView, ListView

from AccountApp.models import Doctor, Specialty
from AccountApp.views import PatientRequiredMixin

from .forms import AppointmentForm
from .models import Appointment

# Correspondance entre la valeur de l'URL et le statut du modèle
STATUTS_URL = {
    'en-attente': Appointment.Status.PENDING,
    'confirme': Appointment.Status.CONFIRMED,
    'annule': Appointment.Status.CANCELLED,
}


def RdvParStatut(request, status):
    statut = STATUTS_URL[status]
    rdvs = Appointment.objects.filter(status=statut).select_related('doctor', 'patient')
    context = {'rdvs': rdvs, 'statut': statut.label}
    return render(request, 'AppointmentApp/rdv_par_statut.html', context)


class ListRdv(ListView):
    model = Appointment
    template_name = 'AppointmentApp/list_rdv.html'
    context_object_name = 'rdvs'


class DetailRdvView(DetailView):
    model = Appointment
    template_name = 'AppointmentApp/detail_rdv.html'
    context_object_name = 'rdv'


class PrendreRdv(PatientRequiredMixin, CreateView):
    model = Appointment
    form_class = AppointmentForm  # champs : doctor, appointment_date, reason
    template_name = 'AppointmentApp/prendre_rdv.html'
    success_url = reverse_lazy('mes_rdv')

    def get_form(self, form_class=None):
        form = super().get_form(form_class)
        # Filtre éventuel de la liste des médecins par spécialité (?specialite=<id>)
        specialite = self.request.GET.get('specialite')
        if specialite:
            form.fields['doctor'].queryset = Doctor.objects.filter(specialties__id=specialite)
        return form

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['specialites'] = Specialty.objects.order_by('name')
        context['specialite_choisie'] = self.request.GET.get('specialite', '')
        return context

    def form_valid(self, form):
        # Le patient n'est pas choisi : c'est le patient connecté
        form.instance.patient = self.request.user.patient
        form.instance.status = Appointment.Status.PENDING
        return super().form_valid(form)
