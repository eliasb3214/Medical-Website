from flask_wtf import FlaskForm
from wtforms import StringField, EmailField, PasswordField, DateField, FloatField, SelectField, HiddenField, FileField
from wtforms.validators import DataRequired


class SignupPatientForm(FlaskForm):
    date_of_birth = DateField('Date of Birth', validators=[DataRequired()])
    height = FloatField('Height', validators=[DataRequired()])
    weight = FloatField('Weight', validators=[DataRequired()])
    blood_type = StringField('Blood Type', validators=[DataRequired()])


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
    new_password = PasswordField('New_password', validators=[DataRequired()])


class ChangePasswordForm(FlaskForm):
    old_password = PasswordField('Old Password', validators=[DataRequired()])
    new_password = PasswordField('New Password', validators=[DataRequired()])


class ChangeGroupFrom(FlaskForm):
    user_id = HiddenField('user_id')
    user_group = SelectField('User Group', choices=[('Patient', 'Patient'), (
        'Medical Staff', 'Medical Staff'), ('User Admin', 'User Admin')], validators=[DataRequired()])
