import datetime


class Appointment:
    def __init__(self, patient_id, doctor_id, apt_time, status, location, description):
        if not isinstance(int, patient_id) or patient_id is None:
            raise ValueError()
        if not isinstance(int, doctor_id) or doctor_id is None:
            raise ValueError()
        if not isinstance(datetime, apt_time):
            raise ValueError()
        if not isinstance(int, status) or status > 1 or status < -1:
            raise ValueError()
        if not isinstance(str, location):
            raise ValueError()
        if not isinstance(str, description):
            raise ValueError()
        self.apt_time = apt_time
        self.status = status
        self.location = location
        self.description = description
        self.id = None
        self.doctor_id = doctor_id
        self.patient_id = patient_id

    def __repr__(self):
        return f'Appointment({self.patient_id}, {self.doctor_id}, {self.apt_time}, {self.status}, {self.location}, {self.description})'

    def __str__(self):
        return f'Appointment Time: {self.apt_time}. Status: {self.status}. Location: {self.location}. Description: {self.description}'
