from functools import wraps

from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin
from django.http import HttpResponse, HttpResponseForbidden
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse_lazy
from django.views.decorators.http import require_POST
from django.views.generic import CreateView, DeleteView, ListView, UpdateView

from AppointmentApp.models import Appointment

from .forms import PatientCreationForm
from .models import Doctor, Patient


# ---------------------------------------------------------------------------
# Accès réservé aux patients connectés
# ---------------------------------------------------------------------------

def patient_required(view_func):
    """Un utilisateur sans objet patient (ex. médecin) reçoit une réponse 403."""
    @wraps(view_func)
    def wrapper(request, *args, **kwargs):
        if not hasattr(request.user, 'patient'):
            return HttpResponseForbidden("Accès réservé aux patients.")
        return view_func(request, *args, **kwargs)
    return wrapper


class PatientRequiredMixin(LoginRequiredMixin):
    """Non connecté -> page de login ; connecté mais pas patient -> 403."""
    def dispatch(self, request, *args, **kwargs):
        if not request.user.is_authenticated:
            return self.handle_no_permission()
        if not hasattr(request.user, 'patient'):
            return HttpResponseForbidden("Accès réservé aux patients.")
        return super().dispatch(request, *args, **kwargs)


# ---------------------------------------------------------------------------
# Page d'accueil & authentification
# ---------------------------------------------------------------------------

def home(request):
    return render(request, 'AccountApp/home.html')


class Register(CreateView):
    form_class = PatientCreationForm
    template_name = 'registration/register.html'
    success_url = reverse_lazy('login')


# ---------------------------------------------------------------------------
# Bonjour & médecins
# ---------------------------------------------------------------------------

def bonjour(request, classe):
    return HttpResponse(f"Bonjour {classe}")


def ListMedecin(request):
    doctors = Doctor.objects.all().order_by('username')
    context = {'doctors': doctors}
    return render(request, 'AccountApp/list_medecin.html', context)


class ListMedecinView(ListView):
    model = Doctor
    template_name = 'AccountApp/list_medecin.html'
    context_object_name = 'doctors'
    ordering = ['username']


def DetailMedecin(request, id):
    doctor = get_object_or_404(Doctor, pk=id)  # 404 si le médecin n'existe pas
    appointments = doctor.appointments.select_related('patient')
    context = {'doctor': doctor, 'appointments': appointments}
    return render(request, 'AccountApp/detail_medecin.html', context)


class ListPatient(ListView):
    model = Patient
    template_name = 'AccountApp/list_patient.html'
    context_object_name = 'patients'
    ordering = ['username']


# ---------------------------------------------------------------------------
# CRUD RendezVous du patient connecté
# ---------------------------------------------------------------------------

@login_required
@patient_required
def MesRdv(request):
    rdvs = Appointment.objects.filter(patient=request.user.patient).order_by('appointment_date')
    return render(request, 'AccountApp/mes_rdv.html', {'rdvs': rdvs})


@login_required
@patient_required
def DetailRdv(request, pk):
    # 404 si le RDV n'existe pas ou n'appartient pas au patient connecté
    rdv = get_object_or_404(Appointment, pk=pk, patient=request.user.patient)
    return render(request, 'AppointmentApp/detail_rdv.html', {'rdv': rdv})


class UpdateRdv(PatientRequiredMixin, UpdateView):
    model = Appointment
    fields = ['appointment_date', 'reason']  # le statut n'est pas modifiable par le patient
    template_name = 'AccountApp/update_rdv.html'
    context_object_name = 'rdv'
    success_url = reverse_lazy('mes_rdv')

    def get_queryset(self):
        # Modifiable uniquement tant que le RDV est « En attente »
        return Appointment.objects.filter(
            patient=self.request.user.patient,
            status=Appointment.Status.PENDING,
        )


@login_required
@patient_required
@require_POST
def AnnulerRdv(request, pk):
    rdv = get_object_or_404(Appointment, pk=pk, patient=request.user.patient)
    rdv.status = Appointment.Status.CANCELLED
    rdv.save(update_fields=['status', 'updated_at'])
    return redirect('mes_rdv')


class DeleteRdv(PatientRequiredMixin, DeleteView):
    model = Appointment
    template_name = 'AccountApp/delete_rdv.html'
    context_object_name = 'rdv'
    success_url = reverse_lazy('mes_rdv')

    def get_queryset(self):
        return Appointment.objects.filter(patient=self.request.user.patient)
