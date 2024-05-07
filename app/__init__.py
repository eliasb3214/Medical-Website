from flask import Flask
import click
from .dbmanager import close_db, init_db_command, get_db
import os
from flask_login import LoginManager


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
    def load_user(id):
        user = get_db().get_user_by_id(id)
        if user is not None:
            print(user.user_group)
            return user

    init_app(app)
    return app


def init_app(app):
    from .home_view import bp as home_bp
    app.register_blueprint(home_bp)

    from .auth_views import bp as auth_bp
    app.register_blueprint(auth_bp)
    
    from .profile_view import bp as profile_bp
    app.register_blueprint(profile_bp)

    from .users_views import bp as users_bp
    app.register_blueprint(users_bp)

    app.cli.add_command(init_db_command)
    app.teardown_appcontext(close_db)
    
    from .medical_staff_view import bp as medical_staff_bp
    app.register_blueprint(medical_staff_bp)
