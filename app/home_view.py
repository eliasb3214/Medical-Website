from flask import Blueprint, render_template, redirect, url_for, flash
from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField
from wtforms.validators import DataRequired, Email


bp = Blueprint('home', __name__, url_prefix='/')


@bp.route('')
def home():
    return render_template('home.html')
