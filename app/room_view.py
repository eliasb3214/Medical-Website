from datetime import date
from flask import Blueprint, render_template, flash, redirect, url_for, request
from flask_login import current_user
from .dbmanager import get_db
from .forms import AddRoomForm
from .room import Room

bp = Blueprint('room', __name__, url_prefix='/room/')


@bp.route('/add_room', methods=['GET', 'POST'])
def add_room():
    db = get_db()
    room_form = AddRoomForm()
    if request.method == 'POST':
        room_number = str(room_form.room_number.data)
        description = room_form.description.data
        room_numbers = db.get_all_rooms_numbers()
        for room in room_numbers:
            if room == room_number:
                flash('Room already exists!')
                return redirect(url_for('room.add_room'))
        room = Room(room_number, description)
        db.add_room(room_number, description)
        return redirect(url_for('room.view_rooms'))

    return render_template('addroom.html', room_form=room_form)


@bp.route('/view_rooms', methods=['GET', 'POST'])
def view_rooms():
    db = get_db()
    rooms = db.get_all_rooms()
    return render_template('viewrooms.html', rooms=rooms)
