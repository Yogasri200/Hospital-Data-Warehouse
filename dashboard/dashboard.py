import psycopg2
import pandas as pd


DB_CONFIG = {
    "host": "localhost",
    "database": "hospital_dw",
    "user": "postgres",
    "password": "suba2006"
}


def get_connection():
    return psycopg2.connect(**DB_CONFIG)


def run_query(query):
    """Read-only helper: runs a SELECT and returns a DataFrame."""
    conn = get_connection()
    try:
        return pd.read_sql(query, conn)
    finally:
        conn.close()


# All queries below read the base tables directly (no views needed).
# Nothing here creates, alters or deletes anything in the database.


def get_kpi_data():
    df = run_query("""
        SELECT
            COUNT(*)                          AS total_treatments,
            COALESCE(SUM(cost), 0)            AS total_cost,
            COALESCE(ROUND(AVG(cost), 2), 0)  AS average_cost,
            COALESCE(MIN(cost), 0)            AS minimum_cost,
            COALESCE(MAX(cost), 0)            AS maximum_cost
        FROM hospital_dw.fact_treatment;
    """)
    return df.iloc[0].to_dict()


def get_department_data():
    df = run_query("""
        SELECT
            t.department,
            COUNT(*)                 AS treatment_count,
            SUM(f.cost)              AS total_cost,
            ROUND(AVG(f.cost), 2)    AS average_cost
        FROM hospital_dw.fact_treatment f
        JOIN hospital_dw.dim_treatment t
            ON f.treatment_key = t.treatment_key
        GROUP BY t.department
        ORDER BY total_cost DESC;
    """)
    return df.to_dict(orient="records")


def get_disease_data():
    df = run_query("""
        SELECT
            disease,
            COUNT(*)                 AS treatment_count,
            SUM(cost)                AS total_cost,
            ROUND(AVG(cost), 2)      AS average_cost
        FROM hospital_dw.fact_treatment
        GROUP BY disease
        ORDER BY total_cost DESC;
    """)
    return df.to_dict(orient="records")


def get_treatment_type_data():
    df = run_query("""
        SELECT
            t.treatment_type,
            COUNT(*)                 AS treatment_count,
            SUM(f.cost)              AS total_cost,
            ROUND(AVG(f.cost), 2)    AS average_cost
        FROM hospital_dw.fact_treatment f
        JOIN hospital_dw.dim_treatment t
            ON f.treatment_key = t.treatment_key
        GROUP BY t.treatment_type
        ORDER BY total_cost DESC;
    """)
    return df.to_dict(orient="records")


def get_yearly_data():
    df = run_query("""
        SELECT
            EXTRACT(YEAR FROM treatment_date)::int AS year,
            COUNT(*)                 AS treatment_count,
            SUM(cost)                AS total_cost,
            ROUND(AVG(cost), 2)      AS average_cost
        FROM hospital_dw.fact_treatment
        GROUP BY 1
        ORDER BY 1;
    """)
    return df.to_dict(orient="records")


def get_total_patients():
    df = run_query("""
        SELECT COUNT(*) AS total_patients
        FROM hospital_dw.dim_patient;
    """)
    return int(df.iloc[0]["total_patients"])


def get_appointment_status_data():
    df = run_query("""
        SELECT
            appointment_status,
            COUNT(*) AS appointment_count
        FROM hospital_dw.fact_appointment
        GROUP BY appointment_status
        ORDER BY appointment_count DESC;
    """)
    return df.to_dict(orient="records")
