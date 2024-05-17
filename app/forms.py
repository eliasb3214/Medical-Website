from flask_wtf import FlaskForm
from wtforms import StringField, EmailField, PasswordField, DateField, FloatField, SelectField, HiddenField, FileField, TimeField
from wtforms.validators import DataRequired
from .dbmanager import get_db
from .db import Database


class SignupPatientForm(FlaskForm):
    email = EmailField('Email', validators=[DataRequired()])
    password = PasswordField('Password', validators=[DataRequired()])
    first_name = StringField('First Name', validators=[DataRequired()])
    last_name = StringField('Last Name', validators=[DataRequired()])
    avatar = FileField('Avatar', validators=[DataRequired()])
    date_of_birth = DateField('Date Of Birth', validators=[DataRequired()])
    height = FloatField('Height (cm)', validators=[DataRequired()])
    weight = FloatField('Weight (kg)', validators=[DataRequired()])
    blood_type = SelectField('Blood Type', choices=[('A+', 'A+'), ('A-', 'A-'), ('B+', 'B+'), (
        'B-', 'B-'), ('AB+', 'AB+'), ('AB-', 'AB-'), ('O+', 'O+'), ('O-', 'O-')], validators=[DataRequired()])


class CreateUserForm(FlaskForm):
    email = EmailField('Email', validators=[DataRequired()])
    password = PasswordField('Password', validators=[DataRequired()])
    first_name = StringField('First Name', validators=[DataRequired()])
    last_name = StringField('Last Name', validators=[DataRequired()])
    avatar = FileField('Avatar', validators=[DataRequired()])
    user_group = SelectField('Group', choices=[('Patient', 'Patient'), (
        'Medical Staff', 'Medical Staff'), ('User Admin', 'User Admin')], validators=[DataRequired()])


class UpdateUserForm(FlaskForm):
    email = EmailField('Email', validators=[DataRequired()])
    password = PasswordField('Password')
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


class DeleteForm(FlaskForm):
    user_id = HiddenField('User ID')


class AddMedicalNoteForm(FlaskForm):
    patient_name = SelectField('Patient Name', validators=[DataRequired()])
    note = StringField('Note', validators=[DataRequired()])


class SpecificDateForNotesForm(FlaskForm):
    date = DateField('Date', validators=[DataRequired()])


class UpdateProfileForm(FlaskForm):
    email = EmailField('Email')
    first_name = StringField('First Name')
    last_name = StringField('Last Name')
    avatar = FileField('Avatar', validators=[DataRequired()])


class AddAppointmentForm(FlaskForm):
    doctor_name = SelectField('Doctor Name', validators=[DataRequired()])
    appointment_date = DateField(
        'Appointment Date', validators=[DataRequired()])
    appointment_time = TimeField(
        'Appointment Time', validators=[DataRequired()])
    location = SelectField('Location', validators=[DataRequired()])
    description = StringField('Description', validators=[DataRequired()])


class ScheduleAppointmentForm(FlaskForm):
    patient_name = SelectField('Patient Name', validators=[DataRequired()])
    appointment_date = DateField(
        'Appointment Date', validators=[DataRequired()])
    appointment_time = TimeField(
        'Appointment Time', validators=[DataRequired()])
    location = SelectField('Location', validators=[DataRequired()])
    description = StringField('Description', validators=[DataRequired()])


class AddNoteAttachementForm(FlaskForm):
    attachment = FileField('Attachment', validators=[DataRequired()])


class AllergyForm(FlaskForm):
    allergy = SelectField('Allergy', validators=[DataRequired()])


class AddAllergyForm(FlaskForm):
    name = StringField('Allergy Name', validators=[DataRequired()])
    description = StringField('Description', validators=[DataRequired()])


class DecideAppointmentForm(FlaskForm):
    decision = SelectField('Decision', choices=[('Pending', 'Pending'), (
        'Accept', 'Accept'), ('Decline', 'Decline')], validators=[DataRequired()])


class AddRoomForm(FlaskForm):
    room_number = StringField('Room Number', validators=[DataRequired()])
    description = StringField('Description', validators=[DataRequired()])


class UpdateAppointmentInfo(FlaskForm):
    doctor_name = SelectField('Doctor Name', validators=[DataRequired()])
    appointment_date = DateField(
        'Appointment Date', validators=[DataRequired()])
    appointment_time = TimeField(
        'Appointment Time', validators=[DataRequired()])
    location = SelectField('Location', validators=[DataRequired()])
    description = StringField('Description', validators=[DataRequired()])
