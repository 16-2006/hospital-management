from django.db import models

# Create your models here.
class Doctor(models.Model):
    doctor_id =models.AutoField(primary_key =True)
    doctor_name = models.CharField(max_length = 100)
    doctor_specialization = models.CharField(max_length =100)
    contact_number = models.CharField(max_length = 15)

    def __str__(self):
        return self.doctor_name
class Patient(models.Model):
    patient_id =models.AutoField(primary_key= True)
    patient_name = models.CharField(max_length = 100)
    age = models.IntegerField()
    gender = models.CharField(max_length = 10)
    contact_number = models.CharField(max_length = 15)

    def __str__(self):
        return self.patient_name
class Appointment(models.Model):
    doctor = models.ForeignKey(Doctor, on_delete=models.CASCADE)
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE)
    date_time = models.DateTimeField()
    def __str__(self):
        return f"{self.patient}-{self.doctor}"