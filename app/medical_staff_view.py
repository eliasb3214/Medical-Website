from datetime import date
from flask import Blueprint, render_template, flash, redirect, url_for, request
from flask_login import current_user
from .dbmanager import get_db
from .forms import AddMedicalNoteForm


bp = Blueprint('medical_staff', __name__, url_prefix='/medical_staff/')


@bp.route('/add_medical_notes', methods=['GET', 'POST'])
def add_medical_notes():
    form = AddMedicalNoteForm()
    db = get_db()
    patients = db.get_all_patients()
    if request.method == 'POST':
        patient_name = request.form['patient_name']
        # Check if the first name + last name match
        patient = next((patient for patient in patients if patient_name ==
                       patient.first_name + ' ' + patient.last_name), None)
        if patient is None:
            flash('Patient not found.')
            return redirect(url_for('medical_staff.add_medical_notes'))
        patient_email = patient.email
        patient_id = db.get_user_id_by_email(patient_email)
        note = request.form['note']
        note_taker_id = current_user.user_id
        db.add_medical_notes(patient_id, note_taker_id, note)
        return redirect(url_for('medical_staff.add_medical_notes'))
    return render_template('addnotes.html', patients=patients, form=form)
