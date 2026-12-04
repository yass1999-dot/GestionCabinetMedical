from django.db import models
from django.contrib.auth.models import AbstractUser
from django.core.validators import MinLengthValidator,MaxLengthValidator,RegexValidator
from django.utils import timezone
from django.core.exceptions import ValidationError
# Create your models here.

numberValidator= RegexValidator(
regex=r'^\d{8}$',
message="doit contenir exactement 8 chiffres"
)
def birth_date_validator(date):
    if date >= timezone.localdate():
        raise ValidationError("La date doit être antérieure que la date d'aujourd'hui.")
class User (AbstractUser):
    pass

class Doctor (User):
    license_number = models.CharField(max_length=6,unique=True,blank=False, validators=[MinLengthValidator(6),MaxLengthValidator(6)])
    phone = models.CharField(max_length=8,unique=True, validators=[RegexValidator(regex=r'^\d{8}$', message="doit contenir exactement 8 chiffres")])
    specialities= models.ManyToManyField('AccountApp.Speciality',related_name="Doctors")
    created_at=models.DateTimeField(auto_now_add=True)
    update_at=models.DateTimeField(auto_now=True)
    class Meta():
        verbose_name = "Doctor"
        verbose_name_plural = "Doctors"
    def __str__(self):
            return f'Dr. {self.first_name} {self.last_name}'     
        
class Patient (User):
    national_id=models.CharField(max_length=8,unique=True) 
    phone= models.CharField(max_length=8,unique=True)
    birth_date=models.DateField(validators=[birth_date_validator])
    created_at=models.DateTimeField(auto_now_add=True)
    update_at=models.DateTimeField(auto_now=True)
    class Meta():
        verbose_name = "Patient"
        verbose_name_plural = "Patients"
    def __str__(self):
                return f'P. {self.first_name} {self.last_name}'    
class Speciality(models.Model):
    name= models.CharField(max_length=50, blank=False)
    created_at=models.DateTimeField(auto_now_add=True)
    update_at=models.DateTimeField(auto_now=True)
    class Meta():
        verbose_name = "Speciality"
        verbose_name_plural = "Specialities"
    def __str__(self):
        return f'{self.name}'    
    
