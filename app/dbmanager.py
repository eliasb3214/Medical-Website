'''from flask import current_app
from flask import g
import os
from .db import Database
from .fake_db import FakeDB
import click


def get_db():
    testing = current_app.config['TESTING']
    if testing:
        if 'db' not in g:
            g.db = FakeDB()
    else:
        if 'db' not in g:
            g.db = Database()
    return g.db


def close_db(_):
    db = g.pop('db', None)
    if db is not None:
        db.close()


def init_db():
    db = get_db()
    db.run_file('app/setup.sql')
    db.run_file('app/users.sql')


@click.command('init-db')
def init_db_command():
    init_db()
    click.echo('Initializing the database')'''
