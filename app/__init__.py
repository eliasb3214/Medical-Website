from flask import Flask, render_template
import click 
from .dbmanager import close_db, init_db_command 
import os

app = Flask(__name__)

def create_app(test_config=False):
    app = Flask(__name__, instance_relative_config=True)
    app.config.from_mapping(
        SECRET_KEY=os.environ['FLASK_SECRET'],
        TESTING=False
    )
    app.config.update({"TESTING": False})
    init_app(app)
    return app

def init_app(app):
    from .home_view import bp as home_bp
    app.register_blueprint(home_bp)
    
    app.cli.add_command(init_db_command)
    app.teardown_appcontext(close_db)

