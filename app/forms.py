from flask_wtf import FlaskForm
from wtforms import StringField, EmailField, PasswordField
from wtforms.validators import DataRequired


class SignupForm(FlaskForm):
    email = EmailField('Email', validators=[DataRequired()])
    password = PasswordField('Password', validators=[DataRequired()])
    first_name = StringField('First name', validators=[DataRequired()])
    last_name = StringField('Last Name', validators=[DataRequired()])


class LoginForm(FlaskForm):
<<<<<<< HEAD
    email = EmailField('Email', validators=[DataRequired()])
    password = PasswordField('Password', validators=[DataRequired()])
=======
    email = EmailField('email', validators=[DataRequired()])
    password = PasswordField('password', validators=[DataRequired()])

class ForgotPasswordForm(FlaskForm):
    email = EmailField('email', validators=[DataRequired()])
    new_password = PasswordField('new_password', validators=[DataRequired()])

class ChangePasswordForm(FlaskForm):
    old_password = PasswordField('old_password', validators=[DataRequired()])
    new_password = PasswordField('new_password', validators=[DataRequired()])
>>>>>>> 868634fa41bab7cec28cc4b3f2208379b25752ed
