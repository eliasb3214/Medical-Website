import oracledb
import os

from .appointment import Appointment
from app.patient import Patient
from .user import User, API_Token
from datetime import datetime
from .allergy import Allergy
from .note import Note
from flask import current_app


class Database:
    def __init__(self, autocommit=True):
        self.__connection = oracledb.connect(user=os.environ['DBUSER'], password=os.environ['DBPWD'],
                                             host="198.168.52.211", port=1521, service_name="pdbora19c.dawsoncollege.qc.ca")
        self.__connection.autocommit = autocommit

    def run_file(self, file_path):
        statement_parts = []
        with self.__connection.cursor() as cursor:
            with open(file_path, 'r') as f:
                for line in f:
                    statement_parts.append(line)
                    if line.strip('\n').strip('\n\r').strip().endswith(';'):
                        statement = "".join(
                            statement_parts).strip().rstrip(';')
                        if statement:
                            try:
                                cursor.execute(statement)
                            except Exception as e:
                                print(e)
                        statement_parts = []

    def get_patient_by_id(self, id):
        patient = None
        with self.__get_cursor() as cursor:
            cursor.execute(
                'select u.id, u.email, u.password, u.first_name, u.last_name, u.avatar_path, u.is_blocked, p.dob, p.blood_type, p.height, p.weight from medical_users u join medical_patients p on u.id = p.id where u.id=:id', id=id
            )
            row = cursor.fetchone()
            if row:
                user = User(row[1], row[2], row[3], row[4], row[5])
                user.user_id = row[0]
                user.is_blocked = row[6]
                patient = Patient(
                    user, row[0], row[7], row[8], row[9], row[10])
        return patient

    def update_patient(self, patient):
        with self.__get_cursor() as cursor:
            cursor.execute(
                'UPDATE medical_patients SET dob=:dob, blood_type=:blood_type, height=:height, weight=:weight WHERE id=:id',
                dob=patient.dob,
                blood_type=patient.blood_type,
                height=patient.height,
                weight=patient.weight,
                id=patient.id
            )

    def delete_patient(self, id):
        with self.__get_cursor() as cursor:
            cursor.execute(
                'DELETE FROM medical_patients WHERE id = :id', id=id
            )

    def get_all_users(self):
        users = []
        cursor = self.__get_cursor()
        results = cursor.execute(
            'select id, email, password, first_name, last_name, avatar_path, user_group, is_blocked from medical_users order by id asc'
        )
        if results:
            for row in results:
                user = User(row[1], row[2], row[3], row[4], row[5])
                user.user_id = row[0]
                user.user_group = row[6]
                user.is_blocked = row[7]
                users.append(user)
        return users

    def get_user_by_id(self, id):
        user = None
        with self.__get_cursor() as cursor:
            cursor.execute(
                'select id, email, password, first_name, last_name, avatar_path, user_group, is_blocked from medical_users where id=:id', id=id
            )
            row = cursor.fetchone()
            if row:
                user = User(row[1], row[2], row[3], row[4], row[5])
                user.user_id = row[0]
                user.user_group = row[6]
                user.is_blocked = row[7]
        return user

    def get_user_by_email(self, email):
        user = None
        with self.__get_cursor() as cursor:
            cursor.execute(
                'select id, email, password, first_name, last_name, avatar_path, user_group, is_blocked from medical_users where email=:email', email=email
            )
            row = cursor.fetchone()
            if row:
                user = User(row[1], row[2], row[3], row[4], row[5])
                user.user_id = row[0]
                user.user_group = row[6]
                user.is_blocked = row[7]
        return user

    def get_user_id_by_email(self, email):
        with self.__get_cursor() as cursor:
            cursor.execute(
                'select id from medical_users where email=:email', email=email
            )
            row = cursor.fetchone()
            if row:
                return row[0]
        return None

    def add_user(self, user):
        if not isinstance(user, User):
            raise TypeError("Expected User object")
        with self.__get_cursor() as cursor:
            cursor.execute(
                'insert into medical_users (email, password, first_name, last_name, avatar_path) values (:email, :password, :first_name, :last_name, :avatar_path)',
                email=user.email,
                password=user.password,
                first_name=user.first_name,
                last_name=user.last_name,
                avatar_path=user.avatar_path
            )

    def create_user(self, user):
        if not isinstance(user, User):
            raise TypeError("Expected User object")
        with self.__get_cursor() as cursor:
            cursor.execute(
                'insert into medical_users (email, password, first_name, last_name, avatar_path, user_group, is_blocked) values (:email, :password, :first_name, :last_name, :avatar_path, :user_group, :is_blocked)',
                email=user.email,
                password=user.password,
                first_name=user.first_name,
                last_name=user.last_name,
                avatar_path=user.avatar_path,
                user_group=user.user_group,
                is_blocked=0
            )

    def admin_update_user(self, user_id, first_name, last_name, email, password):
        with self.__get_cursor() as cursor:
            cursor.execute(
                'update medical_users set first_name=:first_name, last_name=:last_name, email=:email, password=:password where id=:id',
                first_name=first_name,
                last_name=last_name,
                email=email,
                password=password,
                id=user_id
            )

    def delete_user(self, user):
        if not isinstance(user, User):
            raise TypeError("Expected User object")
        with self.__get_cursor() as cursor:
            cursor.execute(
                'delete from medical_users where id=:id',
                id=user.user_id
            )

    def block_user(self, user):
        if not isinstance(user, User):
            raise TypeError("Expected User object")
        with self.__get_cursor() as cursor:
            cursor.execute(
                'update medical_users set is_blocked=:is_blocked where id=:id',
                is_blocked=1,
                id=user.user_id
            )

    def unblock_user(self, user):
        if not isinstance(user, User):
            raise TypeError("Expected User object")
        with self.__get_cursor() as cursor:
            cursor.execute(
                'update medical_users set is_blocked=:is_blocked where id=:id',
                is_blocked=0,
                id=user.user_id
            )

    def add_patient(self, patient, user_id):
        if not isinstance(patient, Patient):
            raise TypeError("Expected Patient object")
        with self.__get_cursor() as cursor:
            cursor.execute(
                'insert into medical_patients (id, dob, blood_type, height, weight) values (:user_id, :date_of_birth, :blood_type, :height, :weight)',
                user_id=user_id,
                date_of_birth=patient.dob,
                blood_type=patient.blood_type,
                height=patient.height,
                weight=patient.weight
            )
            cursor.execute(
                'update medical_users set user_group=:user_group where id=:id',
                user_group="Patient",
                id=user_id
            )

    def update_password(self, user):
        if not isinstance(user, User):
            raise TypeError("Expected User object")
        with self.__get_cursor() as cursor:
            cursor.execute(
                'update medical_users set password=:password where id=:id',
                password=user.password,
                id=user.user_id
            )

    def update_group(self, user):
        if not isinstance(user, User):
            raise TypeError("Expected User object")
        with self.__get_cursor() as cursor:
            cursor.execute(
                'update medical_users set user_group=:user_group where id=:id',
                user_group=user.user_group,
                id=user.user_id
            )

    def get_all_patients(self):
        patients = []
        with self.__get_cursor() as cursor:
            results = cursor.execute(
                "select u.id, u.email, u.password, u.first_name, u.last_name, u.avatar_path, u.is_blocked, p.dob, p.blood_type, p.height, p.weight from medical_users u join medical_patients p on u.id = p.id where u.user_group = 'Patient' order by u.id asc"
            )
            for row in results:
                user = User(row[1], row[2], row[3], row[4], row[5])
                user.user_id = row[0]
                user.is_blocked = row[6]
                patient = Patient(
                    user, row[0], row[7], row[8], row[9], row[10])
                patients.append(patient)
        return patients

    def add_appointment(self, appointment):
        with self.__get_cursor() as cursor:
            cursor.execute(
                'insert into medical_appointments (patient_id, doctor_id, location, appointment_time, description, status) values (:patient_id, :doctor_id, :location, :appointment_date, :reason, :status)',
                patient_id=appointment.patient_id,
                doctor_id=appointment.doctor_id,
                appointment_date=appointment.apt_time,
                location=appointment.location,
                reason=appointment.description,
                status=appointment.status
            )

    def add_medical_notes(self, patient_id, user_id, note):
        with self.__get_cursor() as cursor:
            cursor.execute(
                'insert into medical_notes (patient_id, note_taker_id, note_date, note) values (:patient_id, :user_id, :note_date, :note)',
                patient_id=patient_id,
                user_id=user_id,
                note=note,
                note_date=datetime.now()
            )

    def add_medical_notes_api(self, note):
        with self.__get_cursor() as cursor:
            cursor.execute(
                'insert into medical_notes (patient_id, note_taker_id, note_date, note) values (:patient_id, :note_taker_id, :note_date, :note)',
                patient_id=note.patient_id,
                note_taker_id=note.note_taker_id,
                note=note.note,
                note_date=note.note_date
            )

    def get_all_notes(self):
        notes = []
        cursor = self.__get_cursor()
        results = cursor.execute(
            'SELECT * FROM medical_notes ORDER BY note_date DESC')
        for row in results:
            notes.append(row)
        return notes
    
    def get_all_notes_on_date(self, date):
        notes = []
        cursor = self.__get_cursor()
        date_str = date.strftime('%Y-%m-%d') # convert date to string
        results = cursor.execute(
            "SELECT id, patient_id, note_taker_id, note_date, note FROM medical_notes WHERE TO_CHAR(note_date, 'YYYY-MM-DD')=:date ORDER BY note_date DESC", 
            date=date_str
            )
        for row in results:
            notes.append(row)
        return notes

    def get_notes_by_user_id(self, user_id):
        cursor = self.__get_cursor()
        results = cursor.execute(
            'SELECT * FROM notes WHERE note_taker_id=:user_id ORDER BY note_date DESC', user_id=user_id)
        return results.fetchall()
    
    def get_all_notes_of_patient(self, patient_id):
        notes = []
        cursor = self.__get_cursor()
        results = cursor.execute(
            'SELECT id, patient_id, note_taker_id, note_date, note FROM medical_notes WHERE patient_id=:patient_id ORDER BY note_date DESC', patient_id=patient_id)
        for row in results:
            note = Note(
                patient_id=row[1],
                note_taker_id=row[2],
                note_date=row[3],
                note=row[4]
            )
            note.id = row[0]
            notes.append(note)
        return notes

    def get_note_by_id(self, id):
        with self.__get_cursor() as cursor:
            cursor.execute(
                'select * from medical_notes where id = :id',
                id=id
            )
            row = cursor.fetchone()
            if row:
                note = Note(
                    patient_id=row[1],
                    note_taker_id=row[2],
                    note_date=row[3],
                    note=row[4]
                )
                note.id = row[0]
                return note
            else:
                return None

    def update_user(self, user_id, email, first_name, last_name, avatar_path):
        cursor = self.__get_cursor()
        cursor.execute(
            'UPDATE medical_users SET email=:email, first_name=:first_name, last_name=:last_name, avatar_path=:avatar_path WHERE id=:user_id', email=email, first_name=first_name, last_name=last_name, avatar_path=avatar_path, user_id=user_id)

    def add_medical_attachment(self, note_id, attachment):
        cursor = self.__get_cursor()
        cursor.execute(
            'INSERT INTO medical_note_attachments (note_id, attachment_path) VALUES (:note_id, :attachment)', note_id=note_id, attachment=attachment)

    def get_all_allergies(self):
        allergies = []
        allergies.append(Allergy('Add a new allergy', ''))
        cursor = self.__get_cursor()
        results = cursor.execute(
            'SELECT * FROM MEDICAL_ALLERGIES')
        for row in results:
            allergy = Allergy(row[1], row[2])
            allergy.id = row[0]
            allergies.append(allergy)
        return allergies

    def update_note(self, note):
        cursor = self.__get_cursor()
        cursor.execute(
            'UPDATE medical_notes SET note=:note WHERE id=:id', note=note.note, id=note.id)

    def get_all_allergies_of_user(self, id):
        allergies = []
        cursor = self.__get_cursor()
        results = cursor.execute(
            'SELECT MPA.PATIENT_ID, MA.ID, MA.NAME, MA.DESCRIPTION FROM MEDICAL_PATIENT_ALLERGIES MPA INNER JOIN MEDICAL_ALLERGIES MA ON MPA.ALLERGY_ID = MA.ID WHERE MPA.PATIENT_ID = :id GROUP BY MPA.PATIENT_ID, MA.ID, MA.NAME, MA.DESCRIPTION', id=id)
        for row in results:
            allergy = Allergy(row[2], row[3])
            allergy.id = row[1]
            allergies.append(allergy)
        return allergies

    def add_new_allergy_for_user(self, patient_id, allergy_id):
        cursor = self.__get_cursor()
        cursor.execute(
            'INSERT INTO MEDICAL_PATIENT_ALLERGIES (PATIENT_ID, ALLERGY_ID) VALUES (:patient_id, :allergy_id)', patient_id=patient_id, allergy_id=allergy_id)

    def add_new_allergy(self, name, description):
        cursor = self.__get_cursor()
        cursor.execute(
            'INSERT INTO MEDICAL_ALLERGIES (NAME, DESCRIPTION) VALUES (:name, :description)', name=name, description=description)

    def get_allergy_by_name(self, name):
        allergy = None
        cursor = self.__get_cursor()
        results = cursor.execute(
            'SELECT * FROM MEDICAL_ALLERGIES WHERE name=:name', name=name
        )
        for row in results:
            allergy = Allergy(row[1], row[2])
            allergy.id = row[0]
        return allergy

    def get_all_patients_name(self):
        patients = []
        cursor = self.__get_cursor()
        results = cursor.execute(
            "select first_name, last_name from medical_users where user_group='Patient'"
        )
        for row in results:
            patients.append(row[0] + ' ' + row[1])
        return patients

    def get_all_doctors_name(self):
        doctors = []
        cursor = self.__get_cursor()
        results = cursor.execute(
            "select first_name, last_name from medical_users where user_group='Medical Staff'"
        )
        for row in results:
            doctors.append(row[0] + ' ' + row[1])
        return doctors

    def get_all_doctors(self):
        cursor = self.__get_cursor()
        results = cursor.execute(
            "select id, first_name, last_name from medical_users where user_group='Medical Staff'"
        )
        return results.fetchall()

    def get_all_rooms_numbers(self):
        rooms = []
        cursor = self.__get_cursor()
        results = cursor.execute(
            "select room_number from medical_rooms"
        )
        for row in results:
            rooms.append(row[0])
        return rooms

    def get_all_rooms(self):
        rooms = []
        cursor = self.__get_cursor()
        results = cursor.execute(
            "select * from medical_rooms"
        )
        for row in results:
            rooms.append(row)
        return rooms

    def get_all_appointments(self):
        appointments = []
        cursor = self.__get_cursor()
        results = cursor.execute(
            "select * from medical_appointments"
        )
        for row in results:
            appointments.append(row)
        return appointments

    def get_appointment_by_id(self, id):
        cursor = self.__get_cursor()
        cursor.execute(
            "select id, patient_id, doctor_id, appointment_time, status, location, description from medical_appointments where id=:id",
            id=id
        )
        row = cursor.fetchone()
        if row:
            appointment = Appointment(
                row[1], row[2], row[3], row[4], row[5], str(row[6]))
            appointment.id = row[0]
        return appointment

    def update_appointment(self, appointment_id, status):
        with self.__get_cursor() as cursor:
            cursor.execute(
                'UPDATE medical_appointments SET status = :status WHERE id = :appointment_id',
                appointment_id=appointment_id,
                status=status
            )

    def delete_appointment(self, id):
        with self.__get_cursor() as cursor:
            cursor.execute(
                'DELETE FROM MEDICAL_APPOINTMENTS WHERE id = :id', id=id
            )

    def update_appointment_info(self, patient_id, doctor_id, apt_time, location, description, id):
        with self.__get_cursor() as cursor:
            cursor.execute(
                'UPDATE medical_appointments SET patient_id = :patient_id, doctor_id = :doctor_id, appointment_time = :apt_time, location = :location, description = :description WHERE id = :id',
                patient_id=patient_id,
                doctor_id=doctor_id,
                apt_time=apt_time,
                location=location,
                description=description,
                id=id
            )

    def delete_note(self, id):
        with self.__get_cursor() as cursor:
            cursor.execute(
                'delete from medical_notes where id = :id',
                id=id
            )

    def get_all_attachments(self, note_id):
        attachments = []
        cursor = self.__get_cursor()
        results = cursor.execute(
            'SELECT attachment_path FROM medical_note_attachments WHERE note_id=:note_id', note_id=note_id)
        for row in results:
            attachment_path = row[0]
            attachments.append(attachment_path)
        return attachments

    def add_room(self, room_number, description):
        with self.__get_cursor() as cursor:
            cursor.execute(
                'insert into medical_rooms (room_number, description) values (:room_number, :description)',
                room_number=room_number,
                description=description
            )

    def add_api_token(self, api_token):
        with self.__get_cursor() as cursor:
            cursor.execute(
                'INSERT INTO MEDICAL_API_TOKENS (USER_ID, TOKEN) VALUES (:user_id, :token)', user_id=api_token.user_id, token=api_token.token
            )

    def delete_api_token(self, api_token):
        with self.__get_cursor() as cursor:
            cursor.execute(
                'DELETE FROM MEDICAL_API_TOKENS WHERE token=:token', token=api_token.token
            )

    def get_api_tokens(self, user_id):
        tokens = []
        cursor = self.__get_cursor()
        results = cursor.execute(
            'SELECT * FROM MEDICAL_API_TOKENS WHERE user_id=:user_id', user_id=user_id
        )
        for row in results:
            token = API_Token(row[0], row[1])
            tokens.append(token)
        return tokens

    def get_user_by_api_token(self, token):
        user = None
        cursor = self.__get_cursor()
        cursor.execute(
            'SELECT u.id, u.email, u.password, u.first_name, u.last_name, u.avatar_path, u.user_group, u.is_blocked FROM medical_users u JOIN medical_api_tokens t ON u.id = t.user_id WHERE t.token = :token', token=token
            )
        row = cursor.fetchone()
        if row:
            user = User(row[1], row[2], row[3], row[4], row[5])
            user.user_id = row[0]
            user.user_group = row[6]
            user.is_blocked = row[7]
        return user

    def close(self):
        '''Closes the connection'''
        if self.__connection is not None:
            self.__connection.close()
            self.__connection = None

    def __get_cursor(self):
        for i in range(3):
            try:
                return self.__connection.cursor()
            except Exception as e:
                self.__reconnect()

    def __reconnect(self):
        try:
            self.close()
        except oracledb.Error as f:
            pass
        self.__connection == self.__connect()

    def __connect(self):
        return oracledb.connect(user=os.environ['DBUSER'], password=os.environ['DBPWD'],
                                host="198.168.52.211", port=1521, service_name="pdbora19c.dawsoncollege.qc.ca")


if __name__ == '__main__':
    print('Provide file to initialize database')
    file_path = input()
    if os.path.exists(file_path):
        db = Database()
        db.run_file(file_path)
        db.close()
    else:
        print('Invalid Path')
