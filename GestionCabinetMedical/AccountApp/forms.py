from django import forms
from django.contrib.auth.forms import UserCreationForm

from .models import Doctor, Patient


class PatientCreationForm(UserCreationForm):
    """Inscription d'un patient : crée en une seule fois l'utilisateur et le patient."""
    class Meta(UserCreationForm.Meta):
        model = Patient
        fields = ('username', 'first_name', 'last_name', 'email',
                  'national_id', 'phone', 'birth_date')
        widgets = {
            'birth_date': forms.DateInput(attrs={'type': 'date'}, format='%Y-%m-%d'),
        }


class DoctorCreationForm(UserCreationForm):
    """Les comptes médecin sont créés uniquement par l'administrateur."""
    class Meta(UserCreationForm.Meta):
        model = Doctor
        fields = ('username', 'license_number', 'phone')
