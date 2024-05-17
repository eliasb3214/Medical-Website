import datetime


class Appointment:
    def __init__(self, patient_id, doctor_id, apt_time, status, location, description):
        if not isinstance(patient_id, int) or patient_id is None:
            raise ValueError("Patient ID must be an integer")
        if not isinstance(doctor_id, int) or doctor_id is None:
            raise ValueError("Doctor ID must be an integer")
        if not isinstance(apt_time, datetime.datetime):
            raise ValueError("Appointment time must be a datetime object")
        if not isinstance(status, int) or status > 1 or status < -1:
            raise ValueError("Status must be an integer between -1 and 1")
        if not isinstance(location, str):
            raise ValueError("Location must be a string")
        if not isinstance(description, str):
            raise ValueError("Description must be a string")
        self.apt_time = apt_time
        self.status = status
        self.location = location
        self.description = description
        self.id = None
        self.doctor_id = doctor_id
        self.patient_id = patient_id

    def from_json(data):
        if not isinstance(data, dict):
            raise TypeError()
        return Appointment(data['patient_id'], data['doctor_id'], data['apt_time'], data['status'], data['location'], data['description'])

    def __repr__(self):
        return f'Appointment({self.patient_id}, {self.doctor_id}, {self.apt_time}, {self.status}, {self.location}, {self.description})'

    def __str__(self):
        return f'Appointment Time: {self.apt_time}. Status: {self.status}. Location: {self.location}. Description: {self.description}'
