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
                    form.first_name.data, form.last_name.data, "temp")
        db.add_user(user)
        return redirect(url_for('auth.login'))
    return render_template('signup.html', form=form)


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
    return render_template('login.html', form=form)


@bp.route('logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for('auth.login'))
