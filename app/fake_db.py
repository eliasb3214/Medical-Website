import datetime
from app.appointment import Appointment
from app.user import User
from app.patient import Patient
from app.note import Note
from werkzeug.security import generate_password_hash


class FakeDB:
    def __init__(self):
        self.users = [User('test@gmail.com', '1234',
                           'Test', 'User', 'image.png')]
        self.users[0].user_id = 1
        self.appointments = [[1, 1, 1, datetime.datetime(
            2021, 12, 12, 12, 0), 0, "Room 1", "Test appointment"]]
        self.patients = [[self.users[0], self.users[0].user_id, datetime.datetime(
            1990, 1, 1), 'A+', float(180), float(80)]]
        self.notes = [[1, 1, 1, datetime.datetime(
            2021, 12, 12, 12, 0), 'this is a test note']]

    def get_user_by_id(self, id):
        match = [user for user in self.users if user.id == id]
        if match:
            return match[0]
        return None

    def get_user_by_email(self, email):
        match = [user for user in self.users if user.email == email]
        if match:
            return match[0]
        return None

    def get_users(self):
        return self.users

    def add_user(self, user):
        if not isinstance(user, User):
            raise TypeError()
        self.users.append(user)

    def delete_user(self, user):
        if not isinstance(user, User):
            raise TypeError()
        self.users.pop(user)

    def get_all_notes(self):
        return self.notes

    def get_all_appointments(self):
        return self.appointments

    def get_all_patients(self):
        return self.patients

    def add_appointment(self, appointment):
        if not isinstance(appointment, Appointment):
            raise TypeError()
        self.appointments.append(appointment)

    def get_appointment_by_id(self, id):
        match = [
            appointment for appointment in self.appointments if appointment[0] == int(id)]
        if match:
            appointment = Appointment(
                match[0][1], match[0][2], match[0][3], match[0][4], match[0][5], match[0][6])
            appointment.id = match[0][0]
            return appointment
        return None

    def get_patient_by_id(self, id):
        match = [
            patient for patient in self.patients if patient.user_id == int(id)]
        if match:
            patient = Patient(
                match[0][0], match[0][1], match[0][2], match[0][3], match[0][4], match[0][5])
            return patient
        return None

    def get_note_by_id(self, id):
        match = [note for note in self.notes if note[0] == int(id)]
        if match:
            note = Note(match[0][1], match[0][2], match[0][3], match[0][4])
            note.id = match[0][0]
            return note
        return None

    def close(self):
        pass

    def clear(self):
        self.data = {}
