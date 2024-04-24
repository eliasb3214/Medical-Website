from flask import Blueprint, render_template, redirect, url_for, flash
from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField
from wtforms.validators import DataRequired, Email


bp = Blueprint('home', __name__, url_prefix='/')
@bp.route('')
def home():
    return redirect(url_for('home.login'))

@bp.route('/login', methods=['GET', 'POST'])
def login():
    form = LoginForm()
    if form.is_submitted():
        if form.validate():
            # Add your login logic here
            # If login is successful, redirect to home page
            return render_template('home.html')
        else:
            # Ensure flash is only called once
            flash('Invalid email. Please try again.', 'error')
    return render_template('login.html', form=form)

class LoginForm(FlaskForm):
    email = StringField('Email', validators=[DataRequired(), Email()])
    password = PasswordField('Password', validators=[DataRequired()])