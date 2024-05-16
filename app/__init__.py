from flask import Flask, abort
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
    app.config['IMAGES'] = os.path.join(app.instance_path, "IMAGES")

    os.makedirs(app.instance_path, exist_ok=True)
    os.makedirs(app.config['IMAGES'], exist_ok=True)

    login_manager = LoginManager()
    login_manager.login_view = 'auth.login'
    login_manager.init_app(app)

    @login_manager.request_loader
    def request_loader(request):
        api_key = request.headers.get('Authorization')
        if api_key:
            if api_key == 'Bearer toto':
                user = get_db().get_user_by_id(1)
                if user:
                    return user
            else:
                abort(401)
        return None

    @login_manager.user_loader
    def load_user(id):
        user = get_db().get_user_by_id(id)
        if user is not None:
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

    from .note_view import bp as note_bp
    app.register_blueprint(note_bp)

    from .appointment_view import bp as appointment_bp
    app.register_blueprint(appointment_bp)

    from .room_view import bp as room_bp
    app.register_blueprint(room_bp)

    from .appointment_api import bp as appointment_api_bp
    app.register_blueprint(appointment_api_bp)
    
    from .note_api import bp as note_api_bp
    app.register_blueprint(note_api_bp)

    from .patient_api import bp as patient_api_bp
    app.register_blueprint(patient_api_bp)