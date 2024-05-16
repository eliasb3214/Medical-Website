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
        
    if request.args:
        id = request.args.get("id")
        if id:
            appointment = get_db().get_appointment_by_id(id)
            if appointment:
                return jsonify(appointment.__dict__)
            else:
                abort(404)
        else:
            abort(400)
                 
    appointments = get_db().get_all_appointments()
    json_apts = [apt.__dict__ for apt in appointments]
    return jsonify(json_apts)



