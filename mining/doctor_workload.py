import pandas as pd
from database.postgres import get_connection


def doctor_workload():

    conn = get_connection()

    query = """
        SELECT
            d.doctor_id,
            d.doctor_name,
            d.department,
            COUNT(f.appointment_key) AS appointment_count,
            COALESCE(SUM(f.consultation_duration_minutes), 0)
                AS total_consultation_minutes,
            COALESCE(AVG(f.consultation_duration_minutes), 0)
                AS average_consultation_minutes
        FROM hospital_dw.dim_doctor d
        LEFT JOIN hospital_dw.fact_appointment f
            ON d.doctor_key = f.doctor_key
        GROUP BY
            d.doctor_id,
            d.doctor_name,
            d.department
        ORDER BY appointment_count DESC;
    """

    df = pd.read_sql(query, conn)

    conn.close()

    return df


if __name__ == "__main__":
    result = doctor_workload()
    print(result)