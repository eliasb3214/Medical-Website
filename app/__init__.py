from flask import Flask
import click 
'''from .dbmanager import close_db, init_db_command '''
import os
from flask_login import LoginManager
from .fake_db import FakeDB

def create_app(test_config=False):
    app = Flask(__name__, instance_relative_config=True)
    app.config.from_mapping(
        SECRET_KEY=os.environ['FLASK_SECRET'],
        TESTING=False
    )
    app.config.update({"TESTING": False})

    db = FakeDB()

    login_manager = LoginManager()
    login_manager.login_view = 'auth.login'
    login_manager.init_app(app)

    @login_manager.user_loader
    def load_user(user_email):
        user = db.get_user_by_email(user_email)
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

