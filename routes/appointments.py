from flask import Blueprint, render_template
from models.appointment import get_all_appointments

appointments_bp = Blueprint("appointments", __name__)


@appointments_bp.route("/appointments")
def appointments():
    appointments = get_all_appointments()
    return render_template(
        "appointments.html",
        appointments=appointments
    )