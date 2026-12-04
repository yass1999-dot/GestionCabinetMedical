from django.db import models
from django.core.validators import FileExtensionValidator
from django.core.exceptions import ValidationError
from django.utils import timezone
from AccountApp.models import Doctor, Patient
# Create your models here.
class Appointment(models.Model):
    reason = models.TextField(max_length=50, blank=True)
    prescription = models.FileField(
    blank=True,
    upload_to='prescriptions/',
    validators=[
        FileExtensionValidator(
            allowed_extensions=['pdf'],
            message="Accepte uniquement des fichiers .pdf"
        )
    ]
)
    def __str__(self):
        return f'{self.reason}'
    class Status(models.TextChoices):
        Pending="Pending","En attente"
        Confirmed="Confirmed","Confirmé"
        Canceled="Canceled","Annulé" 
    #status =models.CharField(max_length=10, choices=(("Pending","En attente"),("Confirmed","Confirmé"),("Canceled","Annulé")), default="Pending")
    Status =models.CharField(max_length=10, choices=Status.choices, default=Status.Pending)
    duration_minutes = models.PositiveIntegerField(default=30)
    doctor= models.ForeignKey(Doctor, related_name="appointments", on_delete=models.CASCADE)
    patient= models.ForeignKey(Patient, related_name="appointments", on_delete=models.CASCADE)
    created_at=models.DateTimeField(auto_now_add=True)
    update_at=models.DateTimeField(auto_now=True)
    appointment_date=models.DateTimeField(blank=False)
    def clean(self):
        modified_date = self._state.adding or (
            Appointment.objects.filter(pk=self.pk,
                                      appointment_date=self.appointment_date).exists())
        
        if modified_date and self.appointment_date<= timezone.now():
            raise ValidationError("La date du rendez-vous doit être postérieure à la date actuelle.")
class Meta():
    ordering = ["appointment_date"]
    constraints=(
        models.UniqueConstraint(
            fields=["doctor", "appointment_date"],
            name="unicity_doctor_patient_date",
            violation_error_message="Le docteur a déjà un rendez-vous à cette date."
        )
    )        
        
