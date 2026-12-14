from flask import Blueprint, render_template
from models.doctor import get_all_doctors

doctors_bp = Blueprint("doctors", __name__)


@doctors_bp.route("/doctors")
def doctors():
    doctors = get_all_doctors()
    return render_template("doctors.html", doctors=doctors)