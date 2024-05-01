from flask import Blueprint, redirect, render_template, request, url_for, flash
from werkzeug.security import check_password_hash, generate_password_hash

from app.patient import Patient
from .dbmanager import get_db
from .forms import LoginForm, SignupForm, ForgotPasswordForm, ChangePasswordForm
from .user import User
from flask_login import login_user, logout_user, login_required, current_user


bp = Blueprint('auth', __name__, url_prefix='/auth/')


@bp.route('signup', methods=['GET', 'POST'])
def signup():
    form = SignupForm()

    if request.method == 'POST' and form.validate_on_submit():
        password_hash = generate_password_hash(form.password.data)
        patient = Patient(form.email.data, password_hash,
                    form.first_name.data, form.last_name.data, 
                    form.user_id.data, form.date_of_birth.data, 
                    form.blood_type.data, form.height.data, 
                    form.weight.data)
        get_db().add_patient(patient)
        return redirect(url_for('auth.login'))
    return render_template('signup.html', form=form)


@bp.route('login', methods=['GET', 'POST'])
def login():
    form = LoginForm()

    if request.method == 'POST' and form.validate_on_submit():
        user = get_db().get_user_by_email(form.email.data)
        if check_password_hash(user.password, form.password.data):
            login_user(user, remember=False)
            return redirect(url_for('home.home'))
        else:
            flash('Incorrect Info')
    return render_template('login.html', form=form)


@bp.route('logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for('auth.login'))

@bp.route('forgot_password', methods=['GET', 'POST'])
def forgot_password():
    form = ForgotPasswordForm()

    if request.method == 'POST' and form.validate_on_submit():
        user = get_db().get_user_by_email(form.email.data)
        if user:
            user.password = generate_password_hash(form.new_password.data)
            get_db().update_password(user)
            flash('Password changed successfully')
            return redirect(url_for('auth.login'))
        else:
            flash('User not found')
    return render_template('forgotpassword.html', form=form)

@bp.route('change_password', methods=['GET', 'POST'])
def change_password():
    form = ChangePasswordForm()

    if request.method == 'POST' and form.validate_on_submit():
        user = current_user
        if check_password_hash(user.password, form.old_password.data):
            user.password = generate_password_hash(form.new_password.data)
            get_db().update_password(user)
            flash('Password changed successfully')
            return redirect(url_for('auth.login'))
        else:
            flash('Old password does not match')
    return render_template('changepassword.html', form=form)
