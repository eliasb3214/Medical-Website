from flask import Blueprint, redirect, render_template, request, url_for, flash
from werkzeug.security import check_password_hash, generate_password_hash
from fake_db import FakeDB
from forms import LoginForm, SignupForm
from user import User
from flask_login import login_user, logout_user, login_required
bp = Blueprint('auth', __name__, url_prefix='/auth/')

@bp.route('login', methods=['GET', 'POST'])
def login():
    form = LoginForm()
    if request.method == 'POST' and form.validate_on_submit():
        user = get_db().get_user_by_email(form.email.data)
