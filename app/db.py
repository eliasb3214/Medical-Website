import oracledb
import os

from app.patient import Patient
from .user import User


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

    def get_all_user(self):
        users = []
        cursor = self.__get_cursor()
        results = cursor.execute(
            'select id, email, password, first_name, last_name, avatar_path from medical_users'
        )
        if results:
            for row in results:
                user = User(row[1], row[2], row[3], row[4])
                user.id = row[0]
                users.append(user)
        return users

    def get_user_by_id(self, id):
        user = None
        with self.__get_cursor() as cursor:
            cursor.execute(
                'select id, email, password, first_name, last_name, avatar_path from medical_users where id=:id', id=id
            )
            row = cursor.fetchone()
            if row:
                user = User(row[1], row[2], row[3], row[4])
                user.id = row[0]
        return user

    def get_user_by_email(self, email):
        user = None
        with self.__get_cursor() as cursor:
            cursor.execute(
                'select id, email, password, first_name, last_name, avatar_path from medical_users where email=:email', email=email
            )
            row = cursor.fetchone()
            if row:
                user = User(row[1], row[2], row[3], row[4])
                user.id = row[0]
        return user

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

    # def add_patient(self, patient):
    #     if not isinstance(patient, Patient):
    #         raise TypeError("Expected Patient object")
    #     with self.__get_cursor() as cursor:
    #         cursor.execute(
    #             'insert into medical_users (email, password, first_name, last_name, avatar_path) values (:email, :password, :first_name, :last_name, :avatar_path)',
    #             email=patient.email,
    #             password=patient.password,
    #             first_name=patient.first_name,
    #             last_name=patient.last_name,
    #             avatar_path=patient.avatar_path
    #         )
    #         cursor.execute(
    #             'insert into medical_patients (id, dob, blood_type, height, weight) values (:user_id, :date_of_birth, :blood_type, :height, :weight)',
    #             user_id=patient.user_id,
    #             date_of_birth=patient.dob,
    #             blood_type=patient.blood_type,
    #             height=patient.height,
    #             weight=patient.weight
    #         )

    def update_password(self, user):
        if not isinstance(user, User):
            raise TypeError("Expected User object")
        with self.__get_cursor() as cursor:
            cursor.execute(
                'update medical_users set password=:password where id=:id',
                password=user.password,
                id=user.id
            )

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
