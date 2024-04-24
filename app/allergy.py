class Allergy:
    def __init__(self, name, description):
        if not isinstance(str, name):
            raise ValueError()
        if not isinstance(str, description):
            raise ValueError()
        self.name = name
        self.description = description
        self.id = None

    def __repr__(self):
        return f'Allergy({self.name}, {self.description})'

    def __str__(self):
        return f'{self.name}: {self.description}'
