from flask import Blueprint, abort, jsonify, request
from flask_login import login_required, current_user
from .dbmanager import get_db
from .patient import Patient
from .auth_views import requires_api_token

bp = Blueprint('patient_api', __name__, url_prefix='/api/patient/')

@bp.route('', methods=['GET', 'POST', 'PUT', 'DELETE'])
@login_required
@requires_api_token
def handle_patients():
    if request.method == 'POST':
        if current_user.user_group != 'Administrator' or current_user.user_group != 'User Administrator':
            abort(403)
        data = request.json
        patient = Patient.from_json(data)
        get_db().add_patient(patient)

    if request.method == 'GET':
        if request.args:
            id = request.args.get("id")
            if id:
                patient = get_db().get_patient_by_id(id)
                if patient:
                    patient_dict = {
                        "user_id": patient.user_id,
                        "dob": patient.dob.isoformat(),
                        "blood_type": patient.blood_type,
                        "height": patient.height,
                        "weight": patient.weight
                    }
                    return jsonify(patient_dict)
                else:
                    abort(404)
            else:
                abort(400)
        else:
            patients = get_db().get_all_patients()
            json_patients = [{
                "user_id": patient.user_id,
                "dob": patient.dob.isoformat(),
                "blood_type": patient.blood_type,
                "height": patient.height,
                "weight": patient.weight
            } for patient in patients]
            return jsonify(json_patients)

    if request.method == 'PUT':
        if current_user.user_group != 'Administrator' or current_user.user_group != 'User Administrator':
            abort(403)
        if 'id' in request.args:
            id = request.args['id']
            data = request.json
            patient = get_db().get_patient_by_id(id)
            if patient:
                updated_patient = Patient.from_json(data)
                updated_patient.id = id
                get_db().update_patient(updated_patient)
                return jsonify({"message": "Patient updated"}), 200
            else:
                abort(404)
        else:
            abort(400)

    if request.method == 'DELETE':
        if current_user.user_group != 'Administrator' or current_user.user_group != 'User Administrator':
            abort(403)
        if 'id' in request.args:
            id = request.args['id']
            patient = get_db().get_patient_by_id(id)
            if patient:
                get_db().delete_patient(id)
                return jsonify({"message": "Patient deleted"}), 200
            else:
                abort(404)
        else:
            abort(400)

    else:
        abort(405)