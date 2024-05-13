class Room:
    def __init__(self, room_number, description):
        if not isinstance(room_number, str):
            raise ValueError()
        if not isinstance(description, str):
            raise ValueError()
        self.room_number = room_number
        self.description = description

    def __repr__(self):
        return f'Room({self.room_number}, {self.description})'

    def __str__(self):
        return f'{self.room_number}: {self.description}'
