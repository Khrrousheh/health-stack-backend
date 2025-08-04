import pytest
from rest_framework.test import APIClient
from core.models import User
from appointments.models import Appointment
from django.utils.timezone import now, timedelta

@pytest.mark.django_db
def test_specialist_can_create_medical_record():
    client = APIClient()
    patient = User.objects.create_user(username="pat1", password="pass", role="patient")
    specialist = User.objects.create_user(username="doc1", password="pass", role="physician")

    appointment = Appointment.objects.create(
        patient=patient, specialist=specialist, scheduled_time=now() + timedelta(days=1)
    )

    client.force_authenticate(user=specialist)

    response = client.post("/api/records/", {
        "patient": patient.id,
        "appointment": appointment.id,
        "notes": "Follow-up needed."
    })

    assert response.status_code == 201
    assert response.data["created_by"] == specialist.id
