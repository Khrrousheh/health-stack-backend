import pytest
from records.serializers import MedicalRecordSerializer
from core.models import User
from appointments.models import Appointment
from django.utils.timezone import now, timedelta

@pytest.mark.django_db
def test_medical_record_serializer_valid():
    patient = User.objects.create_user(username="pat1", password="pass", role="patient")
    gp = User.objects.create_user(username="gp1", password="pass", role="gp")
    appointment = Appointment.objects.create(patient=patient, specialist=gp, scheduled_time=now() + timedelta(days=1))

    context = {"request": type('obj', (object,), {'user': gp})}

    data = {
        "patient": patient.id,
        "appointment": appointment.id,
        "notes": "Treatment notes.",
    }

    serializer = MedicalRecordSerializer(data=data, context=context)
    assert serializer.is_valid(), serializer.errors
    record = serializer.save()
    assert record.created_by == gp
