from django.http import HttpResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse, reverse_lazy
from django.views.decorators.http import require_POST
from django.views.generic import DeleteView, ListView, UpdateView

from AppointmentApp.models import Appointment

from .models import Doctor, Patient


# ---------------------------------------------------------------------------
# Partie IV - Function-Based Views
# ---------------------------------------------------------------------------

def bonjour(request, classe):
    return HttpResponse(f"Bonjour {classe}")


def ListMedecin(request):
    doctors = Doctor.objects.all().order_by('username')
    context = {'doctors': doctors}
    return render(request, 'AccountApp/list_medecin.html', context)


def DetailMedecin(request, id):
    doctor = get_object_or_404(Doctor, pk=id)  # 404 si le médecin n'existe pas
    appointments = doctor.appointments.select_related('patient')
    context = {'doctor': doctor, 'appointments': appointments}
    return render(request, 'AccountApp/detail_medecin.html', context)


# ---------------------------------------------------------------------------
# Partie V - Vues génériques et formulaires (CRUD selon la liste des RDV)
# ---------------------------------------------------------------------------

class ListMedecinView(ListView):
    """Réécriture de ListMedecin avec ListView (même gabarit que la partie IV)."""
    model = Doctor
    template_name = 'AccountApp/list_medecin.html'
    context_object_name = 'doctors'
    ordering = ['username']


class ListPatient(ListView):
    model = Patient
    template_name = 'AccountApp/list_patient.html'
    context_object_name = 'patients'
    ordering = ['username']


def MesRdv(request, patient_id):
    patient = get_object_or_404(Patient, pk=patient_id)  # 404 si le patient n'existe pas
    rdvs = Appointment.objects.filter(patient=patient).order_by('appointment_date')
    context = {'patient': patient, 'rdvs': rdvs}
    return render(request, 'AccountApp/mes_rdv.html', context)


class UpdateRdv(UpdateView):
    model = Appointment
    fields = ['appointment_date', 'reason']  # le statut n'est pas modifiable par le patient
    template_name = 'AccountApp/update_rdv.html'
    context_object_name = 'rdv'

    def get_queryset(self):
        # Modification possible uniquement tant que le RDV est « En attente »
        # et seulement pour un RDV de ce patient
        return Appointment.objects.filter(
            status=Appointment.Status.PENDING,
            patient_id=self.kwargs['patient_id'],
        )

    def get_success_url(self):
        return reverse('mes_rdv', args=[self.kwargs['patient_id']])


@require_POST
def AnnulerRdv(request, patient_id, pk):
    rdv = get_object_or_404(Appointment, pk=pk, patient_id=patient_id)
    rdv.status = Appointment.Status.CANCELLED
    rdv.save(update_fields=['status', 'updated_at'])
    return redirect('mes_rdv', patient_id=patient_id)


class DeleteRdv(DeleteView):
    model = Appointment
    template_name = 'AccountApp/delete_rdv.html'
    context_object_name = 'rdv'
    success_url = reverse_lazy('list_patient')

    def get_queryset(self):
        return Appointment.objects.filter(patient_id=self.kwargs['patient_id'])
