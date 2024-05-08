from .user import User


class AdminUser(User):
    def __init__(self, email, password, first_name, last_name, avatar_path):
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
        self.avatar_path = avatar_path
        self.id = None
        self.user_group = "User Administrator"

    def __str__(self):
        return f'{self.first_name} {self.last_name}'

    def is_authenticated(self):
        return True

    def is_active(self):
        return True

    def is_anonymous(self):
        return False

    def get_id(self):
        return self.user_id
