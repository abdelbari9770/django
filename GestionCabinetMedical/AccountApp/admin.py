from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from AppointmentApp.admin import AppointmentInline

from .forms import DoctorCreationForm, PatientCreationForm
from .models import Doctor, Patient, Specialty, User


@admin.register(User)
class CustomUserAdmin(UserAdmin):
    # Formulaire de création : on ajoute prénom, nom et e-mail
    # (le mot de passe reste géré et haché par UserAdmin)
    add_fieldsets = UserAdmin.add_fieldsets + (
        ("Informations personnelles", {"fields": ("first_name", "last_name", "email")}),
    )


@admin.register(Specialty)
class SpecialtyAdmin(admin.ModelAdmin):
    list_display = ('name',)
    search_fields = ('name',)
    ordering = ('name',)


@admin.register(Patient)
class PatientAdmin(UserAdmin):
    # Hérite de UserAdmin : le mot de passe est toujours haché
    add_form = PatientCreationForm
    add_fieldsets = (
        (None, {'fields': ('username', 'first_name', 'last_name', 'email',
                           'national_id', 'phone', 'birth_date',
                           'password1', 'password2')}),
    )
    fieldsets = UserAdmin.fieldsets + (
        ('Patient', {'fields': ('national_id', 'phone', 'birth_date')}),
    )
    list_display = ('last_name', 'first_name', 'national_id', 'phone', 'birth_date')
    list_filter = ()
    search_fields = ['last_name', 'first_name', 'national_id']
    ordering = ('last_name',)
    list_per_page = 20
    inlines = [AppointmentInline]

    def get_readonly_fields(self, request, obj=None):
        # national_id (CIN) est un identifiant métier : non modifiable après création
        return ['national_id'] if obj else []


@admin.register(Doctor)
class DoctorAdmin(UserAdmin):
    add_form = DoctorCreationForm
    add_fieldsets = (
        (None, {'fields': ('username', 'license_number', 'phone',
                           'password1', 'password2')}),
    )
    fieldsets = UserAdmin.fieldsets + (
        ('Médecin', {'fields': ('license_number', 'phone', 'specialties')}),
    )
    list_display = ('last_name', 'first_name', 'license_number', 'phone')
    list_filter = ('specialties',)
    filter_horizontal = ['groups', 'user_permissions', 'specialties']
    # search_fields obligatoire pour l'auto-complétion de AppointmentAdmin (admin.E040)
    search_fields = ['license_number', 'last_name', 'first_name']
    ordering = ('last_name',)
    list_per_page = 20

    def get_readonly_fields(self, request, obj=None):
        # license_number est un identifiant métier : non modifiable après création
        return ['license_number'] if obj else []
