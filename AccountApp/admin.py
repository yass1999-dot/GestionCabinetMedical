from django.contrib import admin
from AccountApp.models import User, Doctor, Patient, Speciality
from AppointmentApp.models import Appointment
# Register your models here.


#ajouter le formulaire du rendez-vous comme un tableau
#class appointmentDoctor(admin.TabularInline):
   # model=Appointment
   # extra=1
class appointmentDoctor(admin.StackedInline):
   model=Appointment
   extra=1   

class doctorAdmin(admin.ModelAdmin):
    inlines=[appointmentDoctor]    



admin.site.register(Doctor, doctorAdmin)
admin.site.register(User)
admin.site.register(Patient)
admin.site.register(Speciality)