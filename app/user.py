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
        self.email = email
        self.password = password
        self.first_name = first_name
        self.last_name = last_name
        self.avatar_path = avatar_path
        self.user_id = None
        self.user_group = None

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

    def __str__(self):
        return f"{self.first_name} {self.last_name}"


class API_Token():
    def __init__(self, user_id, token):
        if not isinstance(int, user_id):
            raise TypeError()
        if not isinstance(str, token):
            raise TypeError()
        self.user_id = user_id
        self.token = token

    def __repr__(self):
        return f'API_Token({self.user_id}, {self.token})'

    def __str__(self):
        return f'{self.token}'
