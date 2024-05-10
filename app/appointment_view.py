from datetime import date
from flask import Blueprint, render_template, flash, redirect, url_for, request
from flask_login import current_user
from .dbmanager import get_db
from .forms import AddAppointmentForm
from .note import Note
from .appointment import Appointment
from datetime import datetime

bp = Blueprint('appointment', __name__, url_prefix='/appointment/')

@bp.route('/add_appointment', methods=['GET', 'POST'])
def add_appointment():
    appointment_form = AddAppointmentForm()
    db = get_db()
    if request.method == 'POST':
        current_user_id = db.get_user_id_by_email(current_user.email)
        doctor_name = appointment_form.doctor_name.data
        for doctor in db.get_all_users():
            if doctor_name == doctor.first_name + ' ' + doctor.last_name:
                doctor_id = doctor.user_id
        location = appointment_form.location.data
        appointment_date = appointment_form.appointment_date.data
        appointment_time = appointment_form.appointment_time.data
        appointment_datetime = datetime.combine(appointment_date, appointment_time)
        description = appointment_form.description.data
        appointment = Appointment(current_user_id, doctor_id, appointment_datetime, 0, location, description)
        db.add_appointment(appointment)
        return redirect(url_for('appointment.add_appointment'))
    return render_template('addappointment.html', appointment_form=appointment_form)