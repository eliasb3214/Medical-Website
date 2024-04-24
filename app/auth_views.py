from flask import Blueprint, redirect, render_template, request, url_for, flash
from werkzeug.security import check_password_hash, generate_password_hash
from .fake_db import FakeDB
from .forms import LoginForm, SignupForm
from .user import User
from flask_login import login_user, logout_user, login_required

bp = Blueprint('auth', __name__, url_prefix='/auth/')
db = FakeDB()


@bp.route('signup', methods=['GET', 'POST'])
def signup():
    form = SignupForm()

    if request.method == 'POST' and form.validate_on_submit():
        password_hash = generate_password_hash(form.password.data)
        user = User(form.email.data, password_hash,
                    form.first_name.data, form.last_name.data)
        db.add_user(user)
        redirect(url_for('auth.login'))
    # TODO: Change to signup template
    return render_template('SIGNUP TEMPLATE', form=form)


@bp.route('login', methods=['GET', 'POST'])
def login():
    form = LoginForm()

    if request.method == 'POST' and form.validate_on_submit():
        user = db.get_user_by_email(form.email.data)
        if check_password_hash(user.password, form.password.data):
            login_user(user, remember=False)
            return redirect(url_for('home.home'))
        else:
            flash('Incorrect Info')
    # TODO: Change template to Login template
    return render_template('LOGIN template', form=form)

@bp.route('logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for('auth.login'))