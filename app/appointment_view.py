from datetime import date
from flask import Blueprint, render_template, flash, redirect, url_for, request
from flask_login import current_user
from .dbmanager import get_db
from .forms import AddAppointmentForm, DecideAppointmentForm, ScheduleAppointmentForm
from .note import Note
from .appointment import Appointment
from datetime import datetime

bp = Blueprint('appointment', __name__, url_prefix='/appointment/')


@bp.route('/add_appointment', methods=['GET', 'POST'])
def add_appointment():
    appointment_form = AddAppointmentForm()
    doctor_names = get_db().get_all_doctors_name()
    rooms = get_db().get_all_rooms_numbers()
    appointment_form.doctor_name.choices = [(doctor, doctor)
                                            for doctor in doctor_names]
    appointment_form.location.choices = [(room, room) for room in rooms]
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
        appointment_datetime = datetime.combine(
            appointment_date, appointment_time)
        description = appointment_form.description.data
        appointment = Appointment(
            current_user_id, doctor_id, appointment_datetime, 0, location, description)
        db.add_appointment(appointment)
        return redirect(url_for('appointment.view_appointments'))
    return render_template('addappointment.html', appointment_form=appointment_form)


@bp.route('/schedule_appointment', methods=['GET', 'POST'])
def schedule_appointment():
    schedule_appointment_form = ScheduleAppointmentForm()
    patient_names = get_db().get_all_patients_name()
    rooms = get_db().get_all_rooms_numbers()
    schedule_appointment_form.patient_name.choices = [(patient, patient)
                                                      for patient in patient_names]
    schedule_appointment_form.location.choices = [
        (room, room) for room in rooms]
    db = get_db()
    if request.method == 'POST':
        doctor_id = current_user.user_id
        patient_name = schedule_appointment_form.patient_name.data
        for patient in db.get_all_users():
            if patient_name == patient.first_name + ' ' + patient.last_name:
                patient_id = patient.user_id
        location = schedule_appointment_form.location.data
        appointment_date = schedule_appointment_form.appointment_date.data
        appointment_time = schedule_appointment_form.appointment_time.data
        appointment_datetime = datetime.combine(
            appointment_date, appointment_time)
        description = schedule_appointment_form.description.data
        appointment = Appointment(
            patient_id, doctor_id, appointment_datetime, 0, location, description)
        db.add_appointment(appointment)
        return redirect(url_for('appointment.view_appointments'))
    return render_template('scheduleappointment.html', schedule_appointment_form=schedule_appointment_form)


@bp.route('/view_appointments', methods=['GET', 'POST'])
def view_appointments():
    db = get_db()
    appointments = db.get_all_appointments()
    appointment_decide_form = DecideAppointmentForm()
    if current_user.user_group == "Patient":
        appointments = [appointment for appointment in appointments if int(
            appointment[1]) == int(current_user.user_id)]
    elif current_user.user_group == "Medical Staff":
        appointments = [appointment for appointment in appointments if int(
            appointment[2]) == int(current_user.user_id)]
    formatted_appointments = format_appointments(appointments, db)
    if request.method == 'POST' and appointment_decide_form.validate_on_submit():
        action = appointment_decide_form.decision.data
        appointment_id = request.form['appointment_id']
        if action == 'Accept':
            db.update_appointment(appointment_id, 1)
            return redirect(url_for('appointment.view_appointments'))
        if action == 'Decline':
            db.update_appointment(appointment_id, -1)
            return redirect(url_for('appointment.view_appointments'))
        if action == 'Pending':
            db.update_appointment(appointment_id, 0)
            return redirect(url_for('appointment.view_appointments'))
    return render_template('viewappointments.html', appointments=formatted_appointments, appointment_form=appointment_decide_form)


def format_appointments(appointments, db):
    formatted_appointments = []
    for appointment in appointments:
        patient_id = appointment[1]
        doctor_id = appointment[2]
        patient = db.get_user_by_id(patient_id)
        doctor = db.get_user_by_id(doctor_id)
        newAppointment = Appointment(
            appointment[1], appointment[2], appointment[3], appointment[4], appointment[5], str(appointment[6]))
        if patient is not None and doctor is not None:
            patient_name = f"{patient.first_name} {patient.last_name}"
            doctor_name = f"{doctor.first_name} {doctor.last_name}"
            formatted_appointments.append({
                'appointment_id': appointment[0],
                'patient': patient_name,
                'doctor': doctor_name,
                'datetime': appointment[3],
                'location': appointment[5],
                'description': appointment[6],
                'status': 'Pending' if appointment[4] == 0 else 'Accepted' if appointment[4] == 1 else 'Declined'
            })
    return formatted_appointments


@bp.route('view_appointments/update/<int:appointment_id>', methods=['GET', 'POST'])
def update_appointment(appointment_id):
    db = get_db()
    appointment = db.get_appointment_by_id(appointment_id)
    form = AddAppointmentForm()
    doctor_names = db.get_all_doctors_name()
    rooms = db.get_all_rooms_numbers()
    form.doctor_name.choices = [(doctor, doctor)
                                for doctor in doctor_names]
    form.location.choices = [(room, room) for room in rooms]

    if request.method == 'GET':
        for doctor in db.get_all_doctors():
            if doctor[0] == appointment.doctor_id:
                form.doctor_name.data = doctor[1] + ' ' + doctor[2]
        form.appointment_date.data = appointment.apt_time.date()
        form.appointment_time.data = appointment.apt_time.time()
        form.location.data = appointment.location
        form.description.data = appointment.description

    if request.method == 'POST' and form.validate_on_submit():
        for doctor in db.get_all_users():
            if form.doctor_name.data == doctor.first_name + ' ' + doctor.last_name:
                doctor_id = doctor.user_id
        apt_time = datetime.combine(
            form.appointment_date.data, form.appointment_time.data)
        location = form.location.data
        description = form.description.data
        db.update_appointment_info(
            appointment.patient_id, doctor_id, apt_time, location, description, appointment_id)
        return redirect(url_for('appointment.view_appointments'))

    return render_template('editappointment.html', form=form)
