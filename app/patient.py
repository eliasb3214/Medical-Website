from .user import User
import datetime


class Patient(User):
    def __init__(self, user, user_id, dob, blood_type, height, weight):
        if not isinstance(user_id, int) or user_id is None:
            raise ValueError()
        if not isinstance(dob, datetime.date):
            raise ValueError()
        if not isinstance(blood_type, str):
            raise ValueError()
        if not isinstance(height, float):
            raise ValueError()
        if not isinstance(weight, float):
            raise ValueError()
        User.__init__(self, user.email, user.password,
                      user.first_name, user.last_name, user.avatar_path)
        self.user_id = user_id
        self.user_group = "Patient"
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
