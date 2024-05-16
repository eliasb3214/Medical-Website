from flask import Blueprint, render_template, flash, redirect, url_for, request
from werkzeug.security import generate_password_hash
from .dbmanager import get_db
from .user import User
from .forms import ChangeGroupFrom, CreateUserForm, UpdateUserForm

bp = Blueprint('users', __name__, url_prefix='/users/')


@bp.route('', methods=['GET', 'POST'])
def list_all_users():
    db = get_db()
    users = db.get_all_users()
    forms = {user.user_id: ChangeGroupFrom(
        user_id=user.user_id, user_group=user.user_group) for user in users}
    if request.method == 'POST':
        action = request.form.get('action')
        if action == 'update':
            form = ChangeGroupFrom(request.form)
            if form.validate_on_submit():
                user_id = request.form['user_id']
                user = get_db().get_user_by_id(user_id)
                user.user_group = form.user_group.data
                db.update_group(user)
                return redirect(url_for('users.list_all_users'))
    return render_template('users.html', users=users, forms=forms)


@bp.route('/create', methods=['GET', 'POST'])
def create_user():
    form = CreateUserForm()
    if request.method == 'POST' and form.validate_on_submit():
        existing_user = get_db().get_user_by_email(form.email.data)
        if existing_user:
            flash('User already exists')
            return redirect(url_for('users.create_user'))
        user = User(form.email.data, generate_password_hash(form.password.data),
                    form.first_name.data, form.last_name.data, form.avatar.data)
        user.user_group = form.user_group.data
        user.is_blocked = 0
        get_db().create_user(user)
        return redirect(url_for('users.list_all_users'))
    return render_template('createuser.html', form=form)


@bp.route('/delete/<int:user_id>')
def delete_user(user_id):
    user = get_db().get_user_by_id(user_id)
    get_db().delete_user(user)
    return redirect(url_for('users.list_all_users'))


@bp.route('/block/<int:user_id>')
def block_user(user_id):
    user = get_db().get_user_by_id(user_id)
    get_db().block_user(user)
    return redirect(url_for('users.list_all_users'))


@bp.route('/unblock/<int:user_id>')
def unblock_user(user_id):
    user = get_db().get_user_by_id(user_id)
    get_db().unblock_user(user)
    return redirect(url_for('users.list_all_users'))


@bp.route('/update/<int:user_id>', methods=['GET', 'POST'])
def update_user(user_id):
    user = get_db().get_user_by_id(user_id)
    form = UpdateUserForm()

    if request.method == 'GET':
        form.email.data = user.email
        form.first_name.data = user.first_name
        form.last_name.data = user.last_name

    if request.method == 'POST' and form.validate_on_submit():
        email = form.email.data
        allusers = get_db().get_all_users()
        for x in allusers:
            if email == x.email:
                if x.user_id != user_id:
                    flash('User already exists')

                    return redirect(url_for('users.update_user', user_id=user_id))
            
        first_name = form.first_name.data
        last_name = form.last_name.data
        if form.password.data:
            password = generate_password_hash(form.password.data)
        else:
            password = user.password

        get_db().admin_update_user(user_id, first_name, last_name, email, password)

        return redirect(url_for('users.list_all_users'))
    return render_template('admin_updateuser.html', form=form, user=user)
