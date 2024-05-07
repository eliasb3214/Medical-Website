from flask_wtf import FlaskForm
from wtforms import StringField, EmailField, PasswordField, DateField, FloatField, SelectField, HiddenField
from wtforms.validators import DataRequired
from .user import User
from app.db import Database


class SignupPatientForm(FlaskForm):
    date_of_birth = DateField('Date Of Birth', validators=[DataRequired()])
    height = FloatField('Height', validators=[DataRequired()])
    weight = FloatField('Weight', validators=[DataRequired()])
    blood_type = StringField('Blood_type', validators=[DataRequired()])


class SignupForm(FlaskForm):
    email = EmailField('Email', validators=[DataRequired()])
    password = PasswordField('Password', validators=[DataRequired()])
    first_name = StringField('First Name', validators=[DataRequired()])
    last_name = StringField('Last Name', validators=[DataRequired()])


class LoginForm(FlaskForm):
    email = EmailField('Email', validators=[DataRequired()])
    password = PasswordField('Password', validators=[DataRequired()])


class ForgotPasswordForm(FlaskForm):
    email = EmailField('Email', validators=[DataRequired()])
    new_password = PasswordField('New Password', validators=[DataRequired()])


class ChangePasswordForm(FlaskForm):
    old_password = PasswordField('Old Password', validators=[DataRequired()])
    new_password = PasswordField('New Password', validators=[DataRequired()])


class ChangeGroupFrom(FlaskForm):
    user_id = HiddenField('User ID')
    user_group = SelectField('User Group', choices=[('Patient', 'Patient'), (
        'Medical Staff', 'Medical Staff'), ('User Admin', 'User Admin')], validators=[DataRequired()])

class AddMedicalNoteForm(FlaskForm):
    patient_name = StringField('Patient ID')
    # Fetch all patients
    db = Database()
    patients = db.get_all_patients()

    # Create choices from the patient usernames
    choices = [(patient.username, patient.username) for patient in patients]

    # Set the choices for the SelectField
    note = SelectField('Note', choices=choices, validators=[DataRequired()])