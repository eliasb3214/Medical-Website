from flask import Blueprint, render_template, flash, redirect, url_for, request
from .dbmanager import get_db
from .forms import ChangeGroupFrom

bp = Blueprint('admin', __name__, url_prefix='/admin/')


@bp.route('', methods=['GET', 'POST'])
def list_all_users():
    db = get_db()
    users = db.get_all_users() 
    if request.method == 'POST':
        form = ChangeGroupFrom(request.form)
        if form.validate_on_submit():
            user_id = request.form['user_id']
            user = get_db().get_user_by_id(user_id)
            user.user_group = form.user_group.data
            db.update_group(user)
            return redirect(url_for('admin.list_all_users'))
    forms = {user.user_id: ChangeGroupFrom(user_id=user.user_id, user_group=user.user_group) for user in users}
    return render_template('admin_view_users.html', users=users, forms=forms)
