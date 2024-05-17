import os
import secrets
from flask import Blueprint, current_app, render_template, redirect, url_for, flash, request
from .dbmanager import get_db
from flask_login import login_user, logout_user, login_required, current_user
from .forms import UpdateProfileForm, AllergyForm, AddAllergyForm
from .allergy import Allergy, PatientAllergy
from .user import User, API_Token
bp = Blueprint('profile_view', __name__, url_prefix='/profile/')


@bp.route('<int:id>')
@login_required
def profile(id):
    user = get_db().get_user_by_id(id)
    tokens = get_db().get_api_tokens(id)
    if user:
        return render_template('profile.html', tokens=tokens)
    else:
        return 'User not found'


@bp.route('update', methods=['GET', 'POST'])
@login_required
def update_profile():
    update_profile_form = UpdateProfileForm()
    if request.method == 'POST':
        for user in get_db().get_all_users():
            if update_profile_form.email.data == user.email:
                flash("Email already exists")
                return redirect(url_for('profile_view.update_profile'))
        if update_profile_form.email.data != '':
            current_user.email = update_profile_form.email.data
        if update_profile_form.first_name.data != '':
            current_user.first_name = update_profile_form.first_name.data
        if update_profile_form.last_name.data != '':
            current_user.last_name = update_profile_form.last_name.data
        file = update_profile_form.avatar.data
        filename = file.filename
        folder = os.path.join(
            current_app.config['IMAGES'], current_user.email)
        if not os.path.exists(folder):
            os.makedirs(folder)
            path = os.path.join(folder, filename)
        path = os.path.join(folder, filename)
        file.save(path)
        current_user.avatar_path = filename
        get_db().update_user(current_user.user_id, current_user.email,
                             current_user.first_name, current_user.last_name, current_user.avatar_path)
    return render_template('updateprofile.html', form=update_profile_form)


@bp.route('allergies')
def allergies():
    allergies = get_db().get_all_allergies_of_user(current_user.user_id)
    return render_template('view_allergies.html', allergies=allergies)


@bp.route('allergy', methods=['GET', 'POST'])
def allergy():
    allergy_form = AllergyForm()
    allergies = get_db().get_all_allergies()
    allergy_form.choices = allergy_form.allergy.choices = [
        (allergy.name, allergy.name) for allergy in allergies]
    if request.method == 'POST':
        if allergy_form.allergy.data == 'Add a new allergy':
            return redirect(url_for('profile_view.new_allergy'))
        else:
            all_allergies_of_user = get_db().get_all_allergies_of_user(current_user.user_id)
            for allergy in all_allergies_of_user:
                if allergy.name == allergy_form.allergy.data:
                    flash('You already have this allergy!')
                    return redirect(url_for('profile_view.allergy'))
            allergy = get_db().get_allergy_by_name(allergy_form.allergy.data)
            get_db().add_new_allergy_for_user(current_user.user_id, allergy.id)
            flash('Allergy added to your list successfully')
    return render_template('allergy.html', form=allergy_form)


@bp.route('/allergy/new', methods=['GET', 'POST'])
def new_allergy():
    add_allergy_form = AddAllergyForm()

    if request.method == 'POST':
        for allergy in get_db().get_all_allergies():
            if add_allergy_form.name.data == allergy.name:
                flash('Allergy already exists!')
                return redirect(url_for('profile_view.new_allergy'))
        allergy = Allergy(add_allergy_form.name.data,
                          add_allergy_form.description.data)
        get_db().add_new_allergy(allergy.name, allergy.description)
        get_db().add_new_allergy_for_user(current_user.user_id,
                                          get_db().get_allergy_by_name(allergy.name).id)
        flash('Allergy added succesfully!')
        return redirect(url_for('profile_view.allergy'))
    return render_template('add_allergy.html', form=add_allergy_form)


@bp.route('generate', methods=['GET', 'POST'])
@login_required
def generate_token():
    token = secrets.token_urlsafe(32)
    new_token = API_Token(current_user.user_id, token)
    get_db().add_api_token(new_token)
    flash('API Token created successfully')
    return redirect(url_for('profile_view.profile', id=current_user.user_id))
