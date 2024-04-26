from .user import User
import datetime

class Patient(User):
    def __init__(self, email, password, first_name, last_name, user_id, dob, blood_type, height, weight):
        if not isinstance(int, user_id) or user_id is None:
            raise ValueError()
        if not isinstance(datetime, dob):
            raise ValueError()
        if not isinstance(str, blood_type):
            raise ValueError()
        if not isinstance(float, height):
            raise ValueError()
        if not isinstance(float, weight):
            raise ValueError()
        User.__init__(email, password, first_name, last_name)
        self.user_id = user_id
        self.id = None
        self.group = "Patient"
        self.dob = dob
        self.blood_type = blood_type
        self.height = height
        self.weight = weight

    def __repr__(self):
        return f'Patient({self.email}, {self.password}, {self.first_name}, {self.last_name}, {self.user_id}, {self.dob}, {self.blood_type}, {self.height}, {self.weight})'

    def __str__(self):
        return f'{self.first_name} {self.last_name}'
    
    def is_authenticated(self):
        return True

    def is_active(self):
        return True

    def is_anonymous(self):
        return False

    def get_id(self):
        return self.email
