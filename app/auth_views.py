from flask import Blueprint, redirect, render_template, request, send_from_directory, url_for, flash, current_app
from werkzeug.security import check_password_hash, generate_password_hash
import os
from app.patient import Patient
from .dbmanager import get_db
from .forms import LoginForm, SignupForm, ForgotPasswordForm, ChangePasswordForm, SignupPatientForm, DeleteForm
from .user import User
from flask_login import login_user, logout_user, login_required, current_user

bp = Blueprint('auth', __name__, url_prefix='/auth/')


@bp.route('signup', methods=['GET', 'POST'])
def signup():
    patient_form = SignupPatientForm()
    if request.method == 'POST':
        if patient_form.height.data is None or patient_form.weight.data is None:
            flash("Height or weight must be filled with numbers")
            return redirect(url_for('auth.signup'))
        elif patient_form.height.data <= 0 or patient_form.weight.data <= 0:
            flash("Height and weight must be positive")
            return redirect(url_for('auth.signup'))
        elif patient_form.validate_on_submit():
            for user in get_db().get_all_users():
                if patient_form.email.data == user.email:
                    flash("Email already exists")
                    return redirect(url_for('auth.signup'))
            if patient_form.blood_type.data.upper() not in ['A+', 'A-', 'B+', 'B-', 'AB+', 'AB-', 'O+', 'O-']:
                flash("Invalid blood type")
                return redirect(url_for('auth.signup'))
            password_hash = generate_password_hash(patient_form.password.data)

            file = patient_form.avatar.data
            filename = file.filename
            folder = os.path.join(
                current_app.config['IMAGES'], patient_form.email.data)
            if not os.path.exists(folder):
                os.makedirs(folder)
            path = os.path.join(folder, filename)
            file.save(path)

            user = User(patient_form.email.data, password_hash,
                        patient_form.first_name.data, patient_form.last_name.data, filename)
            get_db().add_user(user)
            user_id = get_db().get_user_by_email(user.email).user_id
            patient = Patient(user, user_id, patient_form.date_of_birth.data,
                              patient_form.blood_type.data.upper(), patient_form.height.data, patient_form.weight.data)
            get_db().add_patient(patient, user_id)
            return redirect(url_for('auth.login'))
    return render_template('signup.html', patient_form=patient_form)


@bp.route('login', methods=['GET', 'POST'])
def login():
    form = LoginForm()

    if request.method == 'POST' and form.validate_on_submit():
        user = get_db().get_user_by_email(form.email.data)
        if user:
            if check_password_hash(user.password, form.password.data):
                login_user(user, remember=False)
                return redirect(url_for('home.home'))
            else:
                flash('Incorrect Info')
        else:
            flash('User Not Found')
    return render_template('login.html', form=form)


@bp.route('logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for('home.home'))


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


@bp.route('/avatars/<email>/<filename>')
@login_required
def get_avatar(email, filename):
    return send_from_directory(os.path.join(current_app.config['IMAGES'], email), filename)


@bp.route('add_medical_notes', methods=['GET', 'POST'])
def add_medical_notes():
    db = get_db()
    patients = db.get_all_patients()
    if request.method == 'POST':
        patient_name = request.form['patient_name']
        note = request.form['note']
        note_taker_id = current_user.user_id
        db.add_medical_notes(patient_name, note_taker_id, note)
        return redirect(url_for('auth.add_medical_notes'))
    return render_template('medical_staff_view.html', patients=patients)


@bp.route('delete', methods=['GET', 'POST'])
def delete_user():
    form = DeleteForm()
    if request.method == 'POST':
        user_id = current_user.user_id
        user = get_db().get_user_by_id(user_id)
        get_db().delete_user(user)
        return redirect(url_for('home.home'))
    return render_template('temporarydelete.html', form=form)   