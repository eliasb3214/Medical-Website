from .user import User


class AdminUser(User):
    def __init__(self, user, user_id):
        if not isinstance(user, User):
            raise TypeError()
        User.__init__(self, user.email, user.password,
                      user.first_name, user.last_name, user.avatar_path)
        self.is_blocked = user.is_blocked
        self.id = user_id
        self.user_group = "User Administrator"

    def __str__(self):
        return f'{self.first_name} {self.last_name}'
