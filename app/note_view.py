from datetime import date
from flask import Blueprint, render_template, flash, redirect, url_for, request, current_app, send_from_directory
from flask_login import current_user
from .dbmanager import get_db
from .forms import AddMedicalNoteForm, AddNoteAttachementForm, SpecificDateForNotesForm
from .note import Note
import os
from werkzeug.utils import secure_filename

bp = Blueprint('note', __name__, url_prefix='/note/')


@bp.route('/add_medical_notes', methods=['GET', 'POST'])
def add_medical_notes():
    form = AddMedicalNoteForm()
    form.patient_name.choices = [(patient.first_name + ' ' + patient.last_name, patient.first_name + ' ' + patient.last_name)
                                 for patient in get_db().get_all_patients()]
    db = get_db()
    patients = db.get_all_patients()
    if request.method == 'POST':
        patient_name = request.form['patient_name']
        # Check if the first name + last name match
        patient = next((patient for patient in patients if patient_name ==
                       patient.first_name + ' ' + patient.last_name), None)
        if patient is None:
            flash('Patient not found.')
            return redirect(url_for('note.add_medical_notes'))
        patient_email = patient.email
        patient_id = db.get_user_id_by_email(patient_email)
        note = request.form['note']
        note_taker_id = current_user.user_id
        db.add_medical_notes(patient_id, note_taker_id, note)
        flash('Note added successfully.')
        return redirect(url_for('note.view_medical_notes'))
    return render_template('addnotes.html', patients=patients, form=form)


@bp.route('/view_medical_notes', methods=['GET', 'POST'])
def view_medical_notes():
    db = get_db()
    notes = db.get_all_notes()
    if current_user.user_group == "Patient":
        notes = [note for note in notes if note[1] == current_user.user_id]
    formatted_notes = []
    for note in notes:
        note_taker_id = note[2]
        patient_id = note[1]
        note_taker = db.get_user_by_id(note_taker_id)
        note_id = note[0]
        patient = db.get_user_by_id(patient_id)
        if note_taker is not None and patient is not None:
            note_taker_name = f"{note_taker.first_name} {note_taker.last_name}"
            patient_name = f"{patient.first_name} {patient.last_name}"
            formatted_notes.append({
                'note_id': note_id,
                'note_taker': note_taker_name,
                'patient': patient_name,
                'date': note[3],
                'note': note[4]
            })
        attachment_form = AddNoteAttachementForm()
        if request.method == 'POST' and attachment_form.validate_on_submit():
            note_id = request.form['note_id']
            file = request.files['attachment']
            if file:
                filename = file.filename
                folder = os.path.join(
                    current_app.config['ATTACHMENTS_FOLDER'], filename)
                if not os.path.exists(folder):
                    os.makedirs(folder)
                attachment_path = os.path.join(folder, filename)
                file.save(attachment_path)
                db.add_medical_attachment(note_id, filename)
            return redirect(url_for('note.view_medical_notes'))
    return render_template('viewnotes.html', notes=formatted_notes, attachment_form=attachment_form)


@bp.route('/view_medical_notes/specify', methods=['GET', 'POST'])
def view_medical_notes_specify():
    form = AddMedicalNoteForm()
    form.patient_name.choices = [(patient.first_name + ' ' + patient.last_name, patient.first_name + ' ' + patient.last_name)
                                 for patient in get_db().get_all_patients()]
    db = get_db()
    patients = db.get_all_patients()
    if request.method == 'POST':
        patient_name = request.form['patient_name']
        # Check if the first name + last name match
        patient = next((patient for patient in patients if patient_name ==
                       patient.first_name + ' ' + patient.last_name), None)
        if patient is None:
            flash('Patient not found.')
            return redirect(url_for('note.view_medical_notes_specify'))
        patient_email = patient.email
        patient_id = db.get_user_id_by_email(patient_email)
        return redirect(url_for('note.view_patient_notes', patient_id=patient_id))
    return render_template('note_specify_user.html', patients=patients, form=form)


@bp.route('/view_medical_notes/<int:patient_id>', methods=['GET', 'POST'])
def view_patient_notes(patient_id):
    db = get_db()
    all_notes = db.get_all_notes()
    formatted_notes = []
    attachment_form = AddNoteAttachementForm()
    for note in all_notes:
        if note[1] == patient_id:
            note_taker_id = note[2]
            note_taker = db.get_user_by_id(note_taker_id)
            note_id = note[0]
            if note_taker is not None:
                note_taker_name = f"{note_taker.first_name} {note_taker.last_name}"
                formatted_notes.append({
                    'note_id': note_id,
                    'note_taker': note_taker_name,
                    'patient': db.get_user_by_id(patient_id).first_name,
                    'date': note[3],
                    'note': note[4]
                })
            if request.method == 'POST' and attachment_form.validate_on_submit():
                note_id = request.form['note_id']
                file = request.files['attachment']
                if file:
                    filename = file.filename
                    folder = os.path.join(
                        current_app.config['ATTACHMENTS_FOLDER'], filename)
                    if not os.path.exists(folder):
                        os.makedirs(folder)
                    attachment_path = os.path.join(folder, filename)
                    file.save(attachment_path)
                    db.add_medical_attachment(note_id, filename)
                return redirect(url_for('note.view_patient_notes', patient_id=patient_id))
    if formatted_notes is None:
        flash('No notes found for this patient.')
        return redirect(url_for('note_specify_user.html'))
    return render_template('viewnotes.html', notes=formatted_notes, attachment_form=attachment_form)


@bp.route('/view_medical_notes/specify/date', methods=['GET', 'POST'])
def view_medical_notes_specify_date():
    form = SpecificDateForNotesForm()
    if request.method == 'POST':
        date = request.form['date']
        return redirect(url_for('note.view_notes_by_date', date=date))
    
    return render_template('note_specify_date.html', form=form)


@bp.route('/view_medical_notes/<date>', methods=['GET', 'POST'])
def view_notes_by_date(date):
    db = get_db()
    all_notes = db.get_all_notes_on_date(date)
    formatted_notes = []
    attachment_form = AddNoteAttachementForm()
    for note in all_notes:
        note_taker_id = note[2]
        note_taker = db.get_user_by_id(note_taker_id)
        note_id = note[0]
        if note_taker is not None:
            note_taker_name = f"{note_taker.first_name} {note_taker.last_name}"
            formatted_notes.append({
                'note_id': note_id,
                'note_taker': note_taker_name,
                'patient': db.get_user_by_id(note[1]).first_name,
                'date': note[3],
                'note': note[4]
            })
        if request.method == 'POST' and attachment_form.validate_on_submit():
            note_id = request.form['note_id']
            file = request.files['attachment']
            if file:
                filename = file.filename
                folder = os.path.join(
                    current_app.config['ATTACHMENTS_FOLDER'], filename)
                if not os.path.exists(folder):
                    os.makedirs(folder)
                attachment_path = os.path.join(folder, filename)
                file.save(attachment_path)
                db.add_medical_attachment(note_id, filename)
            return redirect(url_for('note.view_notes_by_date', date=date))
    if formatted_notes is None:
        flash('No notes found for this date.')
        return redirect(url_for('note.view_medical_notes_specify_date'))
    return render_template('viewnotes.html', notes=formatted_notes, attachment_form=attachment_form)


@bp.route('/attachments/<int:note_id>', methods=['GET'])
def list_attachments(note_id):
    db = get_db()
    attachments = db.get_all_attachments(note_id)
    return render_template('all_attachments.html', attachments=attachments)


@bp.route('/download_attachment/<filename>', methods=['GET'])
def download_attachment(filename):
    directory = os.path.join(
        current_app.config['ATTACHMENTS_FOLDER'], filename)
    return send_from_directory(directory, filename, as_attachment=True)


@bp.route('/display_attachment/<filename>', methods=['GET'])
def display_attachment(filename):
    directory = os.path.join(
        current_app.config['ATTACHMENTS_FOLDER'], filename)
    return send_from_directory(directory, filename)
