from flask import Blueprint, abort, jsonify, request
from flask_login import login_required, current_user
from .dbmanager import get_db
from .note import Note
from .auth_views import requires_api_token

bp = Blueprint('note_api', __name__, url_prefix='/api/note/')

@bp.route('', methods=['GET', 'POST', 'PUT', 'DELETE'])
@login_required
@requires_api_token
def get_notes():
    if request.method == 'POST':
        if current_user.user_group != 'Medical Staff' or current_user.user_group != 'Administrator':
            abort(403)
        data = request.json
        note = Note.from_json(data)
        get_db().add_medical_notes_api(note)

    if request.method == 'GET':
        if request.args:
            id = request.args.get("id")
            if id:
                note = get_db().get_note_by_id(id)
                if note:
                    note_dict = {
                        "note_id": note[0],
                        "patient_id": note[1],
                        "note_taker_id": note[2],
                        "note_date": note[3],
                        "note": str(note[4])
                    }
                    return jsonify(note_dict)
                else:
                    abort(404)
            else:
                abort(400)
        else:
            notes = get_db().get_all_notes()
            json_notes = [{
                "note_id": note[0],
                "patient_id": note[1],
                "note_taker_id": note[2],
                "note_date": note[3],
                "note": str(note[4])
            } for note in notes]
            return jsonify(json_notes)

    if request.method == 'PUT':
        if current_user.user_group != 'Medical Staff' or current_user.user_group != 'Administrator':
            abort(403)
        if 'id' in request.args:
            id = request.args['id']
            data = request.json
            note = get_db().get_note_by_id(id)
            if note:
                updated_note = Note(
                    patient_id=data['patient_id'],
                    note_taker_id=data['note_taker_id'],
                    note_date=data['note_date'],
                    note=data['note']
                )
                updated_note.id = id
                get_db().update_note(updated_note)
                return jsonify({"message": "Note updated"}), 200
            else:
                abort(404)
        else:
            abort(400)

    if request.method == 'DELETE':
        if current_user.user_group != 'Medical Staff' or current_user.user_group != 'Administrator':
            abort(403)
        if 'id' in request.args:
            id = request.args['id']
            note = get_db().get_notes_by_user_id(id)
            if note:
                get_db().delete_note(id)
                return jsonify({"message": "Note deleted"}), 200
            else:
                abort(404)
        else:
            abort(400)

    else:
        abort(405)