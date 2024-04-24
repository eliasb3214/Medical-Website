from flask_login import UserMixin


class User(UserMixin):
    def __init__(self, email, password, first_name, last_name) -> None:
        if not isinstance(email, str):
            raise TypeError()
        if not isinstance(password, str):
            raise TypeError()
        if not isinstance(first_name, str):
            raise TypeError()
        if not isinstance(last_name, str):
            raise TypeError()
        self.email = email
        self.password = password
        self.first_name = first_name
        self.last_name = last_name
        self.id = None
