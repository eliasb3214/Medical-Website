from flask_login import UserMixin


class User(UserMixin):
    def __init__(self, email, password, first_name, last_name, avatar_path) -> None:
        if not isinstance(email, str):
            raise TypeError()
        if not isinstance(password, str):
            raise TypeError()
        if not isinstance(first_name, str):
            raise TypeError()
        if not isinstance(last_name, str):
            raise TypeError()
        if not isinstance(avatar_path, str):
            raise TypeError()
        self.email = email
        self.password = password
        self.first_name = first_name
        self.last_name = last_name
        self.avatar_path = avatar_path
        self.id = None

    def is_authenticated(self):
        return True

    def is_active(self):
        return True

    def is_anonymous(self):
        return False

    def get_id(self):
        return self.email
