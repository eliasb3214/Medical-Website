from .patient import Patient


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


class PatientAllergy():
    def __init__(self, patient_id, allergy_id):
        if not isinstance(patient_id) or patient_id is None:
            raise ValueError()
        if not isinstance(allergy_id) or allergy_id is None:
            raise ValueError()
        self.patient_id = patient_id
        self.allergy_id = allergy_id

    def __repr__(self):
        return f'PatientAllergy({self.patient_id}, {self.allergy_id})'
