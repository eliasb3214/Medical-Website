import os
from flask import Blueprint, current_app, render_template, redirect, url_for, flash, request
from .dbmanager import get_db
from flask_login import login_user, logout_user, login_required, current_user
from .forms import UpdateProfileForm
bp = Blueprint('profile_view', __name__, url_prefix='/profile/')


@bp.route('<int:id>')
@login_required
def profile(id):
    db = get_db()
    user = db.get_user_by_id(id)
    if user:
        return render_template('profile.html', user=user)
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
        if update_profile_form.email.data is not '':
            current_user.email = update_profile_form.email.data
        if update_profile_form.first_name.data is not '':
            current_user.first_name = update_profile_form.first_name.data
        if update_profile_form.last_name.data is not '':
            current_user.last_name = update_profile_form.last_name.data
        file = update_profile_form.avatar.data
        filename = file.filename
        folder = os.path.join(
            current_app.config['IMAGES'], update_profile_form.email.data)
        if not os.path.exists(folder):
            os.makedirs(folder)
            path = os.path.join(folder, filename)
        path = os.path.join(folder, filename)
        file.save(path)
        current_user.avatar_path = filename
        get_db().update_user(current_user.user_id, current_user.email,
                             current_user.first_name, current_user.last_name, current_user.avatar_path)
    return render_template('updateprofile.html', form=update_profile_form)
