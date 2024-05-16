from flask import Blueprint, abort, jsonify, request
from flask_login import login_required
from .dbmanager import get_db
from .appointment import Appointment

bp = Blueprint('appointment_api', __name__, url_prefix='/api/appointment/')


@bp.route('', methods=['GET', 'POST'])
@login_required
def get_appointments():
    if request.method == 'POST':
        data = request.json
        appointment = Appointment.from_json(data)
        get_db().add_appointment(appointment)

    if request.method == 'GET':
        if request.args:
            id = request.args.get("id")
            if id:
                appointment = get_db().get_appointment_by_id(id)
                if appointment:
                    appointment_dict = {
                        "appointment_id": appointment[0],
                        "patient_id": appointment[1],
                        "doctor_id": appointment[2],
                        "apt_time": appointment[3],
                        "status": appointment[4],
                        "location": appointment[5],
                        "description": str(appointment[6])
                    }
                    return jsonify(appointment_dict)
                else:
                    abort(404)
            else:
                abort(400)
        else:
            appointments = get_db().get_all_appointments()
            json_apts = [{
                "appointment_id": apt[0],
                "patient_id": apt[1],
                "doctor_id": apt[2],
                "apt_time": apt[3],
                "status": apt[4],
                "location": apt[5],
                "description": str(apt[6])
            } for apt in appointments]
            return jsonify(json_apts)
