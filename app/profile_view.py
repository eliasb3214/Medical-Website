from flask import Blueprint, render_template, redirect, url_for, flash
from .dbmanager import get_db
from flask_login import login_user, logout_user, login_required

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
    
@bp.route('/update/')
@login_required
def update_profile():
    return ''
