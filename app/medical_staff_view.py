from datetime import date
from flask import Blueprint, render_template, flash, redirect, url_for, request
from flask_login import current_user
from .dbmanager import get_db
from .forms import ChangeGroupFrom

bp = Blueprint('medical_staff', __name__, url_prefix='/medical_staff/')


@bp.route('', methods=['GET', 'POST'])
def add_medical_notes():
    db = get_db()
    patients = db.get_all_patients()
    if request.method == 'POST':
        patient_name = request.form['patient_name']
        note = request.form['note']
        note_taker_id = current_user.id
        db.add_medical_notes(patient_name, note_taker_id, note)
        return redirect(url_for('medical_staff.add_medical_notes'))
    return render_template('medical_staff_view.html', patients=patients)