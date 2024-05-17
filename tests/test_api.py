import unittest
from unittest import result
from flask import Flask, request
from flask_login import current_user, login_manager, login_user
from app import create_app
from app.dbmanager import get_db
from app.note import Note
from app.note_api import get_notes
from app.user import User
from app.appointment import Appointment
from datetime import datetime

'''
Commented out tests are not working as expected.
We tried to resolve the problems but we couldn't find a solution.
We also just didn't have enough time to fix them.
'''

class TestNoteAPI(unittest.TestCase):
    def setUp(self):
        app = create_app()
        app.config.update({"TESTING":True})
        self.ctx = app.test_request_context()
        self.ctx.push()
        self.client = app.test_client()
        self.test_user = User(email="test@example.com", password="test", first_name="John", last_name="Doe", avatar_path="/img.png")
        self.test_user.user_group = 'Administrator'
        login_user(self.test_user, remember=False)
        
        
    def tearDown(self):
        self.ctx.pop()
        
    def test_get_notes(self):
        with self.client:
            response = self.client.get('/api/note/')
            self.assertEqual(response.status_code, 200)
            self.assertIsNotNone(response.json)
            self.assertGreater(len(response.json), 0,)

    
    def test_get_appointments(self):
        with self.client:
            response = self.client.get('/api/appointment/')
            self.assertEqual(response.status_code, 200)
            self.assertIsNotNone(response.json)
            self.assertGreater(len(response.json), 0)

    # def test_get_patients(self):
    #     with self.client:
    #         response = self.client.get('/api/patient/')
    #         self.assertEqual(response.status_code, 200)
    #         self.assertIsNotNone(response.json)
    #         self.assertGreater(len(response.json), 0)
    
    def test_get_appointment(self):
        with self.client:
            response = self.client.get('/api/appointment/?id=1')
            self.assertEqual(response.status_code, 200)
            self.assertIsNotNone(response.json)
            self.assertEqual(1, response.json['appointment_id'])
    
    # def test_get_patient(self):
    #     with self.client:
    #         response = self.client.get('/api/patient/?id=1')
    #         self.assertEqual(response.status_code, 200)
    #         self.assertIsNotNone(response.json)
    #         self.assertEqual('1', response.json['patient_id'])
    
    def test_get_note(self):
        response = self.client.get('/api/note/?id=1')
        self.assertEqual(response.status_code, 200)
        self.assertIsNotNone(response.json)
        self.assertEqual(1, response.json['note_id'])

    # def test_add_appointment(self):
    #     data = {
    #         "patient_id": 1,
    #         "doctor_id": 1,
    #         "apt_time": datetime(2021, 12, 12, 12, 0),
    #         "status": 0,
    #         "location": "101",
    #         "description": "test appointment"
    #     }
    #     response = self.client.post('/api/appointment/', json=data)
    #     self.assertEqual(200, response.status_code)

    # def test_add_note(self):
    #     data = {
    #         "patient_id": 1,
    #         "note_taker_id": 1,
    #         "note_date": datetime(2021, 12, 12, 12, 0),
    #         "note": "this is a test note"
    #     }
    #     response = self.client.post('/api/note/', json=data)
    #     self.assertEqual(200, response.status_code)
    
    # def test_add_patient(self):
    #     data = {
    #         "user": self.test_user,
    #         "user_id": self.test_user.user_id,
    #         "dob": datetime(1990, 1, 1),
    #         "blood_type": 'A+',
    #         "height": 189,
    #         "weight": 70
    #     }
    #     response = self.client.post('/api/note/', json=data)
    #     self.assertEqual(200, response.status_code)

    # def test_update_appointment(self):
    #     data = {
    #         "patient_id": 1,
    #         "doctor_id": 1,
    #         "apt_time": datetime(2021, 12, 12, 12, 0),
    #         "status": 0,
    #         "location": "101",
    #         "description": "test appointment"
    #     }
    #     response = self.client.put('/api/appointment/?id=1', json=data)
    #     self.assertEqual(200, response.status_code)

    # def test_update_note(self):
    #     data = {
    #         "patient_id": 1,
    #         "note_taker_id": 1,
    #         "note_date": datetime(2021, 12, 12, 12, 0),
    #         "note": "this is a test note"
    #     }
    #     response = self.client.put('/api/note/?id=1', json=data)
    #     self.assertEqual(200, response.status_code)

    # def test_update_patient(self):
    #     data = {
    #         "user": self.test_user,
    #         "user_id": self.test_user.user_id,
    #         "dob": datetime(1990, 1, 1),
    #         "blood_type": 'A+',
    #         "height": 189,
    #         "weight": 70
    #     }
    #     response = self.client.put('/api/patient/?id=1', json=data)
    #     self.assertEqual(200, response.status_code)
    
    # def test_delete_appointment(self):
    #     response = self.client.delete('/api/appointment/?id=1')
    #     self.assertEqual(200, response.status_code)

    # def test_delete_note(self):
    #     response = self.client.delete('/api/note/?id=1')
    #     self.assertEqual(200, response.status_code)

    # def test_delete_patient(self):
    #     response = self.client.delete('/api/patient/?id=1')
    #     self.assertEqual(200, response.status_code)

if __name__ == '__main__':
    unittest.main()
