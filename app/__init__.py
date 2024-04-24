from flask import Flask
import click
'''from .dbmanager import close_db, init_db_command '''
import os
from flask_login import LoginManager
from .fake_db import FakeDB

db = FakeDB()


def create_app(test_config=False):
    app = Flask(__name__, instance_relative_config=True)
    app.config.from_mapping(
        SECRET_KEY=os.environ['FLASK_SECRET'],
        TESTING=False
    )
    app.config.update({"TESTING": False})

    login_manager = LoginManager()
    login_manager.login_view = 'auth.login'
    login_manager.init_app(app)

    @login_manager.user_loader
    def load_user(email):
        user = db.get_user_by_email(email)
        # Troubleshooting, user isnt being made.. method is returning none
        print(f"Loading email (__INIT__): {email}")
        # Troubleshooting, user inst being made.. method is returning none
        print(f"Loading user (__INIT__ using get_user_by_email): {user}")
        return user

    init_app(app)
    return app


def init_app(app):
    from .home_view import bp as home_bp
    app.register_blueprint(home_bp)

    from .auth_views import bp as auth_bp
    app.register_blueprint(auth_bp)
    '''app.cli.add_command(init_db_command)
    app.teardown_appcontext(close_db)'''
