from django.contrib import admin
from AppointmentApp.models import Appointment

# Register your models here.
@admin.action(description='Confirm selected appointments')
def confirm_appointment(model, request, querySet):
    querySet.update(Status='Confirmed')
@admin.action(description='Cancel selected appointments')
def cancel_appointment(model, request, querySet):
    querySet.update(Status='Canceled')    


@admin.register(Appointment)
class AppointmentAdminPersonnaliser(admin.ModelAdmin):
    actions = [cancel_appointment, confirm_appointment]
    list_display = ('reason', 'Status', 'appointment_date', 'patient', 'doctor')
    list_filter = ('reason', 'Status')
    search_fields = ('reason', 'Status')
    ordering = ('appointment_date',)
    list_per_page = 2
    list_editable = ('Status', 'appointment_date')
    readonly_fields = ('created_at', 'update_at')
    fieldsets = (
        ('rdv information', {'fields' : ('reason', 'Status')}),
        ('rdv date', {'fields' : ('appointment_date', 'duration_minutes')}),
        ('doctor/patient', {'fields' : ('doctor', 'patient')}),
    )