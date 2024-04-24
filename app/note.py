import datetime


class Note:
    def __init__(self, note_date, note):
        if not isinstance(datetime, note_date):
            raise ValueError()
        if not isinstance(str, note):
            raise ValueError()
        self.note_date = note_date
        self.note = note
        self.id = None
        self.patient_id = None
        self.note_taker_id = None

    def __repr__(self):
        return f'Note({self.note_date}, {self.note})'

    def __str__(self):
        return f'{self.note_date}. {self.note}'


class Attachment:
    def __init__(self, attachment_path):
        if not isinstance(str, attachment_path):
            raise ValueError()
        self.attachment_path = attachment_path
        self.note_id = None

    def __repr__(self):
        return f'Attachment({self.attachment_path})'
