from flask_wtf import FlaskForm
from wtforms import StringField, EmailField, PasswordField, DateField, FloatField, SelectField, HiddenField, FileField, DateTimeField
from wtforms.validators import DataRequired
from .dbmanager import get_db

class SignupPatientForm(FlaskForm):
    email = EmailField('Email', validators=[DataRequired()])
    password = PasswordField('Password', validators=[DataRequired()])
    first_name = StringField('First Name', validators=[DataRequired()])
    last_name = StringField('Last Name', validators=[DataRequired()])
    avatar = FileField('Avatar', validators=[DataRequired()])
    date_of_birth = DateField('Date Of Birth', validators=[DataRequired()])
    height = FloatField('Height (cm)', validators=[DataRequired()])
    weight = FloatField('Weight (kg)', validators=[DataRequired()])
    blood_type = SelectField('Blood Type', choices=[('A+', 'A+'), ('A-', 'A-'), ('B+', 'B+'), ('B-', 'B-'), ('AB+', 'AB+'), ('AB-', 'AB-'), ('O+', 'O+'), ('O-', 'O-')], validators=[DataRequired()])


class SignupForm(FlaskForm):
    email = EmailField('Email', validators=[DataRequired()])
    password = PasswordField('Password', validators=[DataRequired()])
    first_name = StringField('First Name', validators=[DataRequired()])
    last_name = StringField('Last Name', validators=[DataRequired()])
    avatar = FileField('Avatar', validators=[DataRequired()])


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
    patient_name = StringField('Patient Name', validators=[DataRequired()])
    note = StringField('Note', validators=[DataRequired()])


class UpdateProfileForm(FlaskForm):
    email = EmailField('Email')
    first_name = StringField('First Name')
    last_name = StringField('Last Name')
    avatar = FileField('Avatar', validators=[DataRequired()])

class AddAppointmentForm(FlaskForm):
    patient_name = StringField('Patient Name', validators=[DataRequired()])
    doctor_name = StringField('Doctor Name', validators=[DataRequired()])
    appointment_time = DateTimeField('Appointment Time', validators=[DataRequired()])
    location = StringField('Location', validators=[DataRequired()])
    description = StringField('Descriptioon', validators=[DataRequired()])
    status = SelectField('Status', choices=[('Pending', 'Pending'), ('Accepted', 'Accepted'), ('Declined', 'Declined')], validators=[DataRequired()])
    
class AddNoteAttachementForm(FlaskForm):
    attachment = FileField('Attachment', validators=[DataRequired()])
    
class AllergyForm(FlaskForm):
    all_allergies = get_db().get_all_allergies()
    allergies = SelectField('Allergy', choices=[(allergy.name) for allergy in all_allergies], validators=[DataRequired()])
    
class AddAllergyForm(FlaskForm):
    name = StringField('Allergy Name', validators=[DataRequired()])
    description = StringField('Description', validators=[DataRequired()])