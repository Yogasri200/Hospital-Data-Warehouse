from flask import Blueprint, render_template
from models.treatment import get_all_treatments

treatments_bp = Blueprint("treatments", __name__)


@treatments_bp.route("/treatments")
def treatments():
    treatments = get_all_treatments()
    return render_template(
        "treatments.html",
        treatments=treatments
    )