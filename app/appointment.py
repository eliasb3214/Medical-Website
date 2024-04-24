import datetime


class Appointment:
    def __init__(self, apt_time, status, location, description):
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
        self.doctor_id = None
        self.patient_id = None

    def __repr__(self):
        return f'Appointment({self.apt_time}, {self.status}, {self.location}, {self.description})'

    def __str__(self):
        return f'Appointment Time: {self.apt_time}. Status: {self.status}. Location: {self.location}. Description: {self.description}'
