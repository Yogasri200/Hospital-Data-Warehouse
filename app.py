from flask import Flask, render_template
from routes.patients import patients_bp
from routes.doctors import doctors_bp
from routes.appointments import appointments_bp
from routes.treatments import treatments_bp
from dashboard.dashboard import (
    get_kpi_data,
    get_department_data,
    get_disease_data,
    get_treatment_type_data,
    get_yearly_data,
    get_total_patients,
    get_appointment_status_data
)
app = Flask(__name__)

app.register_blueprint(patients_bp)
app.register_blueprint(doctors_bp)
app.register_blueprint(appointments_bp)
app.register_blueprint(treatments_bp)


@app.route("/")
def home():
    return render_template("index.html")

@app.route("/dashboard")
def dashboard():
    kpi = get_kpi_data()
    departments = get_department_data()
    diseases = get_disease_data()
    treatment_types = get_treatment_type_data()
    yearly = get_yearly_data()
    kpi["total_patients"] = get_total_patients()
    appointment_status = get_appointment_status_data()

    return render_template(
        "dashboard.html",
        kpi=kpi,
        departments=departments,
        diseases=diseases,
        treatment_types=treatment_types,
        yearly=yearly,
        appointment_status=appointment_status
    )


if __name__ == "__main__":
    app.run(debug=True)