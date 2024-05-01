from flask_wtf import FlaskForm
from wtforms import StringField, EmailField, PasswordField, DateField, FloatField, SelectField, HiddenField
from wtforms.validators import DataRequired


class SignupPatientForm(FlaskForm):
    date_of_birth = DateField('date_of_birth', validators=[DataRequired()])
    height = FloatField('height', validators=[DataRequired()])
    weight = FloatField('weight', validators=[DataRequired()])
    blood_type = StringField('blood_type', validators=[DataRequired()])


class SignupForm(FlaskForm):
    email = EmailField('email', validators=[DataRequired()])
    password = PasswordField('password', validators=[DataRequired()])
    first_name = StringField('first_name', validators=[DataRequired()])
    last_name = StringField('last_name', validators=[DataRequired()])


class LoginForm(FlaskForm):
    email = EmailField('email', validators=[DataRequired()])
    password = PasswordField('password', validators=[DataRequired()])


class ForgotPasswordForm(FlaskForm):
    email = EmailField('email', validators=[DataRequired()])
    new_password = PasswordField('new_password', validators=[DataRequired()])


class ChangePasswordForm(FlaskForm):
    old_password = PasswordField('old_password', validators=[DataRequired()])
    new_password = PasswordField('new_password', validators=[DataRequired()])


class ChangeGroupFrom(FlaskForm):
    user_id = HiddenField('user_id')
    user_group = SelectField('user_group', choices=[('Patient', 'Patient'), (
        'Medical Staff', 'Medical Staff'), ('User Admin', 'User Admin')], validators=[DataRequired()])

class AddMedicalNoteForm(FlaskForm):
    patient_name = StringField('patient_id')
    note = StringField('note', validators=[DataRequired()])