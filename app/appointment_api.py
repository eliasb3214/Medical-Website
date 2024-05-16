from flask import Blueprint, abort, jsonify, request
from flask_login import login_required, current_user
from .dbmanager import get_db
from .appointment import Appointment

bp = Blueprint('appointment_api', __name__, url_prefix='/api/appointment/')

def requires_api_token(func):
    def wrapper(*args, **kwargs):
        print('Call before')
        func(*args, **kwargs)
        print('Call after')
        return func(*args, **kwargs)
    return wrapper


@bp.route('', methods=['GET', 'POST', 'PUT', 'DELETE'])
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
    
    if request.method == 'PUT':
        if current_user.user_group != 'Administrator' or current_user.user_group != 'Medical Staff':
            abort(403)
        if 'id' in request.args:
            id = request.args['id']
            data = request.json
            appointment = get_db().get_appointment_by_id(id)
            if appointment:
                updated_appointment = Appointment(
                    patient_id=data['patient_id'],
                    doctor_id=data['doctor_id'],
                    apt_time=data['apt_time'],
                    status=data['status'],
                    location=data['location'],
                    description=data['description']
                )
                updated_appointment.id = id
                get_db().update_appointment(updated_appointment)
                return jsonify({"message": "Appointment updated"}), 200
            else:
                abort(404)
        else:
            abort(400)
    
    if request.method == 'DELETE':
        if current_user.user_group != 'Administrator':
            abort(403)
        if 'id' in request.args:
            id = request.args['id']
            appointment = get_db().get_appointment_by_id(id)
            if appointment:
                get_db().delete_appointment(id)
                return jsonify({"message": "Appointment deleted"}), 200
            else:
                abort(404)
        else:
            abort(400)
    
    else:
        abort(405) 
