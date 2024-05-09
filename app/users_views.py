from flask import Blueprint, render_template, flash, redirect, url_for, request
from .dbmanager import get_db
from .forms import ChangeGroupFrom, DeleteForm

bp = Blueprint('users', __name__, url_prefix='/users/')


@bp.route('', methods=['GET', 'POST'])
def list_all_users():
    db = get_db()
    users = db.get_all_users()
    forms = {user.user_id: ChangeGroupFrom(
        user_id=user.user_id, user_group=user.user_group) for user in users}
    delete_forms = {user.user_id: DeleteForm(user_id=user.user_id)
                    for user in users}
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
        elif action == 'delete':
            form = DeleteForm(request.form)
            if form.validate_on_submit():
                user_id = request.form['user_id']
                user = get_db().get_user_by_id(user_id)
                db.delete_user(user)
                return redirect(url_for('users.list_all_users'))
    return render_template('users.html', users=users, forms=forms, delete_forms=delete_forms)
