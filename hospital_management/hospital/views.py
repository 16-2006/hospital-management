from django.shortcuts import render, redirect, get_object_or_404
from .models import Doctor, Patient, Appointment
from .forms import DoctorForm, PatientForm, AppointmentForm
from django.utils import timezone
from django.http import HttpResponse

def dashboard(request):
    return render(request, 'hospital/dashboard.html')


def home(request):
    context = {
        'total_doctors': Doctor.objects.count(),
        'total_patients': Patient.objects.count(),
        'total_appointments': Appointment.objects.count(),
    }
    return render(request,'hospital/home.html',context)

def doctor_list(request):
    doctors = Doctor.objects.all()
    return render(request, 'hospital/doctor_list.html',
                  {'doctors': doctors})


def add_doctor(request):
    form = DoctorForm(request.POST or None)

    if form.is_valid():
        form.save()
        return redirect('doctor_list')

    return render(request, 'hospital/doctor_form.html',
                  {'form': form})


def update_doctor(request, pk):
    doctor = get_object_or_404(Doctor, pk=pk)

    form = DoctorForm(
        request.POST or None,
        instance=doctor
    )

    if form.is_valid():
        form.save()
        return redirect('doctor_list')

    return render(request, 'hospital/doctor_form.html',
                  {'form': form})


def delete_doctor(request, pk):
    doctor = get_object_or_404(Doctor, pk=pk)
    doctor.delete()
    return redirect('doctor_list')
def patient_list(request):
    patients = Patient.objects.all()

    return render(request,
                  'hospital/patient_list.html',
                  {'patients': patients})


def add_patient(request):
    form = PatientForm(request.POST or None)

    if form.is_valid():
        form.save()
        return redirect('patient_list')

    return render(request,
                  'hospital/patient_form.html',
                  {'form': form})


def update_patient(request, pk):
    patient = get_object_or_404(Patient, pk=pk)

    form = PatientForm(
        request.POST or None,
        instance=patient
    )

    if form.is_valid():
        form.save()
        return redirect('patient_list')

    return render(request,
                  'hospital/patient_form.html',
                  {'form': form})


def delete_patient(request, pk):
    patient = get_object_or_404(Patient, pk=pk)
    patient.delete()
    return redirect('patient_list')
def appointment_list(request):
    appointments = Appointment.objects.all()

    return render(
        request,
        'hospital/appointment_list.html',
        {'appointments': appointments}
    )


def add_appointment(request):
    form = AppointmentForm(request.POST or None)

    if form.is_valid():
        form.save()
        return redirect('appointment_list')

    return render(
        request,
        'hospital/appointment_form.html',
        {'form': form}
    )


def delete_appointment(request, pk):
    appointment = get_object_or_404(Appointment, pk=pk)
    appointment.delete()

    return redirect('appointment_list')


def update_appointment(request, pk):
    appointment = get_object_or_404(Appointment, pk=pk)

    form = AppointmentForm(
        request.POST or None,
        instance=appointment
    )

    if form.is_valid():
        form.save()
        return redirect('appointment_list')

    return render(
        request,
        'hospital/appointment_form.html',
        {'form': form}
    )
def doctor_appointments(request, doctor_id):
    doctor = Doctor.objects.get(pk=doctor_id)

    appointments = Appointment.objects.filter(
        doctor=doctor
    )

    return render(
        request,
        'hospital/appointment_list.html',
        {'appointments': appointments}
    )
from django.shortcuts import get_object_or_404

def patient_appointments(request, patient_id):
    patient = get_object_or_404(Patient, pk=patient_id)

    appointments = Appointment.objects.filter(
        patient=patient
    )
    
    return render(
        request,
        'hospital/appointment_list.html',
        {'appointments': appointments}
    )
def reports(request):

    total_doctors = Doctor.objects.count()
    total_patients = Patient.objects.count()
    total_appointments = Appointment.objects.count()

    today = timezone.now().date()

    todays_appointments = Appointment.objects.filter(
        appointment_datetime__date=today
    )

    upcoming_appointments = Appointment.objects.filter(
        appointment_datetime__date__gt=today
    )

    context = {
        'total_doctors': total_doctors,
        'total_patients': total_patients,
        'total_appointments': total_appointments,
        'todays_appointments': todays_appointments,
        'upcoming_appointments': upcoming_appointments,
    }

    return render(request,
                  'hospital/report.html',
                  context)