from flask import Blueprint, render_template
from models.patient import get_all_patients

patients_bp = Blueprint("patients", __name__)


@patients_bp.route("/patients")
def patients():
    patients = get_all_patients()
    return render_template("patients.html", patients=patients)