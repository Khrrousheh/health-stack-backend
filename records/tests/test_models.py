import pytest
from core.models import User
from appointments.models import Appointment
from records.models import MedicalRecord
from django.utils.timezone import now, timedelta
from django.core.exceptions import ValidationError

@pytest.mark.django_db
def test_create_valid_medical_record():
    patient = User.objects.create_user(username="pat", password="pass", role="patient")
    doc = User.objects.create_user(username="phys", password="pass", role="physician")
    appointment = Appointment.objects.create(patient=patient, specialist=doc, scheduled_time=now() + timedelta(days=1))

    record = MedicalRecord(patient=patient, appointment=appointment, created_by=doc, notes="All good.")
    record.full_clean()  # Should not raise
    record.save()

    assert MedicalRecord.objects.count() == 1

@pytest.mark.django_db
def test_invalid_creator_role():
    patient = User.objects.create_user(username="pat", password="pass", role="patient")
    another_patient = User.objects.create_user(username="pat2", password="pass", role="patient")
    appointment = Appointment.objects.create(patient=patient, specialist=another_patient, scheduled_time=now() + timedelta(days=1))

    record = MedicalRecord(patient=patient, appointment=appointment, created_by=another_patient, notes="Invalid attempt.")
    with pytest.raises(ValidationError):
        record.full_clean()
