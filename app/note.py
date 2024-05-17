import datetime


class Note:
    def __init__(self, patient_id, note_taker_id, note_date, note):
        if not isinstance(note_date, datetime.datetime):
            raise ValueError()
        if not isinstance(note, str):
            raise ValueError()
        if not isinstance(patient_id, int):
            raise ValueError()
        if not isinstance(note_taker_id, int):
            raise ValueError()
        self.note_date = note_date
        self.note = note
        self.id = None
        self.patient_id = patient_id
        self.note_taker_id = note_taker_id

    def __repr__(self):
        return f'Note({self.patient_id}, {self.note_taker_id}, {self.note_date}, {self.note})'

    def __str__(self):
        return f'{self.note}'

    def from_json(data):
        if not isinstance(data, dict):
            raise TypeError()
        return Note(data['patient_id'], data['note_taker_id'], data['note_date'], data['note'])


class Attachment:
    def __init__(self, note_id, attachment_path):
        if not isinstance(str, attachment_path):
            raise ValueError()
        if not isinstance(int, note_id) or note_id is None:
            raise ValueError()
        self.attachment_path = attachment_path
        self.note_id = note_id

    def __repr__(self):
        return f'Attachment({self.attachment_path})'
