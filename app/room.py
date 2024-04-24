class Room:
    def __init__(self, room_number, description):
        if not isinstance(str, room_number):
            raise ValueError()
        if not isinstance(str, description):
            raise ValueError()
        self.room_number = room_number
        self.description = description
        self.id = None

    def __repr__(self):
        return f'Room({self.room_number}, {self.description})'

    def __str__(self):
        return f'{self.room_number}: {self.description}'
