# 🏥 Hospital Management & Analytics System

A hospital data project that combines a **Flask web app** (MongoDB), a **PostgreSQL data warehouse** with an ETL pipeline, **data mining** (patient clustering, doctor workload) and an analytics **dashboard** with Plotly charts.

## Features

- **Synthetic data generator** (Faker, `en_IN`) – 500 patients, 50 doctors, 2,000 appointments, 2,000 treatment records
- **ETL pipeline** – extract → transform (dedupe, trim, type-cast) → load into a star schema
- **PostgreSQL warehouse** (`hospital_dw`) – patient, doctor, date and treatment dimensions with treatment and appointment facts
- **Flask web app** – pages for patients, doctors, appointments and treatments, backed by MongoDB CRUD models
- **Analytics dashboard** – KPIs (treatments, cost, average cost, total patients), cost by department, disease, treatment type and year, plus appointment status
- **Data mining** – K-Means patient clustering and doctor workload analysis

## Tech Stack

Python 3.13 · Flask · MongoDB (pymongo) · PostgreSQL (psycopg2, SQLAlchemy) · pandas / NumPy · scikit-learn · mlxtend · Plotly · Streamlit · Faker

## Project Structure

```
Hospital/
├── app.py                     # Flask entry point
├── config.py
├── dashboard/dashboard.py     # KPI + chart queries on warehouse views
├── data/                      # Generated CSVs
├── data_generator/generate_data.py
├── database/
│   ├── mongodb.py             # MongoDB connection + collections
│   └── postgres.py            # PostgreSQL connection
├── etl/
│   ├── extract.py             # Read CSVs
│   ├── transform.py           # Clean data
│   ├── load.py                # dim_patient / dim_doctor
│   ├── load_treatments.py     # dim_treatment
│   └── load_fact.py           # fact_treatment
├── mining/
│   ├── patient_clustering.py  # K-Means (k = 3)
│   ├── doctor_workload.py
│   ├── appointment_prediction.py   # planned
│   ├── association_rules.py        # planned
│   └── sequential_patterns.py      # planned
├── models/                    # MongoDB CRUD (patient, doctor, appointment, treatment)
├── routes/                    # Flask blueprints
├── templates/                 # index, dashboard, patients, doctors, appointments, treatments
├── warehouse/                 # schema.sql, dimensions.sql, facts.sql, department.sql
├── test_*.py                  # Insert tests for MongoDB models
└── requirements.txt
```

## Getting Started

### Prerequisites

- Python 3.10+
- PostgreSQL running on `localhost:5432`
- MongoDB running on `localhost:27017`

### 1. Install dependencies

```bash
python -m venv venv
venv\Scripts\activate            # Windows
# source venv/bin/activate       # macOS / Linux

pip install -r requirements.txt
```

### 2. Set up PostgreSQL

```bash
psql -U postgres -c "CREATE DATABASE hospital_dw;"
psql -U postgres -d hospital_dw -f warehouse/schema.sql
psql -U postgres -d hospital_dw -f warehouse/dimensions.sql
psql -U postgres -d hospital_dw -f warehouse/facts.sql
```

Set your own PostgreSQL password in `database/postgres.py`, `dashboard/dashboard.py` and the `etl/load*.py` scripts (or move it to an environment variable). **Never commit real passwords.**

### 3. Generate data and run the ETL

Run from the project root.

```bash
python data_generator/generate_data.py
python etl/load.py              # dim_doctor (call load_patients() too on a first run)
python etl/load_treatments.py   # dim_treatment
python etl/load_fact.py         # fact_treatment
```

### 4. Load MongoDB for the web app

Import the CSVs from `data/` into the `hospital` database collections `patients`, `doctors`, `appointments` and `treatments`, for example:

```bash
mongoimport --db hospital --collection patients     --type csv --headerline --file data/patients.csv
mongoimport --db hospital --collection doctors      --type csv --headerline --file data/doctors.csv
mongoimport --db hospital --collection appointments --type csv --headerline --file data/appointments.csv
mongoimport --db hospital --collection treatments   --type csv --headerline --file data/treatments.csv
```

### 5. Run

```bash
python app.py                          # http://127.0.0.1:5000
python mining/patient_clustering.py    # patient segments
python mining/doctor_workload.py       # doctor workload
```

| Route | Page |
|---|---|
| `/` | Home |
| `/dashboard` | Warehouse analytics |
| `/patients` | Patients |
| `/doctors` | Doctors |
| `/appointments` | Appointments |
| `/treatments` | Treatments |

## Data Warehouse

| Table | Type | Notes |
|---|---|---|
| `dim_patient` | Dimension | name, age, gender, blood group |
| `dim_doctor` | Dimension | department, specialization, experience |
| `dim_treatment` | Dimension | treatment type + department |
| `dim_date` | Dimension | day, month, quarter, year, weekend flag |
| `fact_treatment` | Fact | disease, date, cost |
| `fact_appointment` | Fact | status, waiting time, consultation duration, cost |

## Known Gaps

- `dashboard/dashboard.py` reads views (`vw_kpi_summary`, `vw_department_analysis`, `vw_disease_analysis`, `vw_treatment_type_analysis`, `vw_yearly_analysis`) that are not defined in the included SQL files. Create them before opening `/dashboard`.
- No loader exists yet for `dim_date` or `fact_appointment`, so `mining/doctor_workload.py` returns zero appointments until they are loaded.
- `warehouse/department.sql` references columns that don't exist in the current schema and needs updating.
- `appointment_prediction.py`, `association_rules.py`, `sequential_patterns.py` and `data/hospital_dataset.csv` are empty placeholders.
- The `test_*.py` files insert sample documents into MongoDB; they are not unit tests.

## Author

Built as a Data Warehousing & Data Mining project.

## Project Output

> Figures below were computed with the project's own logic on the included `data/*.csv` files. Warehouse views are not in the repo, so the dashboard numbers are derived directly from `treatments.csv`.

### Dataset

| Entity | Records |
|---|---|
| Patients | 500 |
| Doctors | 50 |
| Appointments | 2,000 |
| Treatments | 2,000 |

### Dashboard KPIs

| Total Treatments | Total Cost | Average Cost | Minimum | Maximum |
|---|---|---|---|---|
| 2,000 | ₹25,447,811 | ₹12,723.91 | ₹500 | ₹24,949 |

### Top 5 departments by total cost

| Department | Treatments | Total Cost (₹) | Avg Cost (₹) |
|---|---|---|---|
| Pediatrics | 426 | 5,637,187 | 13,232.83 |
| Cardiology | 361 | 4,630,477 | 12,826.81 |
| Neurology | 275 | 3,484,781 | 12,671.93 |
| Gynecology | 229 | 2,735,711 | 11,946.34 |
| ENT | 152 | 2,006,045 | 13,197.66 |

### Top 5 diseases by total cost

| Disease | Treatments | Total Cost (₹) | Avg Cost (₹) |
|---|---|---|---|
| Arthritis | 185 | 2,478,574 | 13,397.70 |
| Migraine | 190 | 2,340,563 | 12,318.75 |
| Skin Allergy | 165 | 2,229,978 | 13,515.02 |
| Diabetes | 173 | 2,203,867 | 12,739.12 |
| Asthma | 169 | 2,156,377 | 12,759.63 |

### Top 5 treatment types by total cost

| Treatment | Count | Total Cost (₹) | Avg Cost (₹) |
|---|---|---|---|
| Follow-up Treatment | 303 | 3,874,978 | 12,788.71 |
| Lifestyle Management | 302 | 3,810,504 | 12,617.56 |
| Diagnostic Test | 298 | 3,757,847 | 12,610.22 |
| Surgery | 299 | 3,640,704 | 12,176.27 |
| Regular Checkup | 281 | 3,637,512 | 12,944.88 |

### Yearly trend

| Year | Treatments | Total Cost (₹) | Avg Cost (₹) |
|---|---|---|---|
| 2025 | 1,240 | 15,832,577 | 12,768.21 |
| 2026 | 760 | 9,615,234 | 12,651.62 |

### Appointment status

| Status | Count |
|---|---|
| No Show | 520 |
| Completed | 504 |
| Scheduled | 489 |
| Cancelled | 487 |

### Patient clustering (K-Means, k = 3, `random_state=42`)

| Cluster | Patients | Avg Age | Avg Treatments | Total Cost (₹) |
|---|---|---|---|---|
| 0 | 203 | 44.44 | 2.30 | 4,799,137 |
| 1 | 207 | 42.61 | 4.48 | 11,881,059 |
| 2 | 90 | 41.91 | 6.74 | 8,767,615 |

Clusters are driven mainly by treatment count and total spend: low-use, mid-use and high-frequency patients. Age differs little between them.

### Screens

> Captured from the running Flask app (`http://127.0.0.1:5000`). Totals on the live dashboard (e.g. ₹25,715,898 across 2,000 treatments) differ slightly from the CSV-derived tables above because the Postgres warehouse also holds a few manually added sample records.

**Dashboard – KPIs, department cost and disease split**

![Dashboard overview](docs/dashboard_overview.png)

**Dashboard – treatment type, yearly trend and appointment status**

![Dashboard charts](docs/dashboard_charts.png)

**Home**

![Home](docs/home.png)

**Patients**

![Patients](docs/patients.png)

**Doctors**

![Doctors](docs/doctors.png)

**Appointments**

![Appointments](docs/appointments.png)

**Treatments**

![Treatments](docs/treatments.png)
