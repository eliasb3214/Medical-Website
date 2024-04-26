from .user import User
from werkzeug.security import generate_password_hash


class FakeDB:
    def __init__(self):
        self.users = []
    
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

    def clear(self):
        self.data = {}
