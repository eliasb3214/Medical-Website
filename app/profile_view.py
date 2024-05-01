from flask import Blueprint, render_template, redirect, url_for, flash
from .dbmanager import get_db

bp = Blueprint('profile_view', __name__, url_prefix='/profile/')

@bp.route('<int:id>')
def profile(id):
    db = get_db()
    user = db.get_user_by_id(id)
    if user:
        return render_template('profile.html', user=user)
    else:
        return 'User not found'
    