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


def get_kpi_data():
    conn = get_connection()

    query = """
        SELECT
            total_treatments,
            total_cost,
            average_cost,
            minimum_cost,
            maximum_cost
        FROM hospital_dw.vw_kpi_summary;
    """

    df = pd.read_sql(query, conn)
    conn.close()

    return df.iloc[0].to_dict()


def get_department_data():
    conn = get_connection()

    query = """
        SELECT
            department,
            treatment_count,
            total_cost,
            average_cost
        FROM hospital_dw.vw_department_analysis
        ORDER BY total_cost DESC;
    """

    df = pd.read_sql(query, conn)
    conn.close()

    return df.to_dict(orient="records")


def get_disease_data():
    conn = get_connection()

    query = """
        SELECT
            disease,
            treatment_count,
            total_cost,
            average_cost
        FROM hospital_dw.vw_disease_analysis
        ORDER BY total_cost DESC;
    """

    df = pd.read_sql(query, conn)
    conn.close()

    return df.to_dict(orient="records")


def get_treatment_type_data():
    conn = get_connection()

    query = """
        SELECT
            treatment_type,
            treatment_count,
            total_cost,
            average_cost
        FROM hospital_dw.vw_treatment_type_analysis
        ORDER BY total_cost DESC;
    """

    df = pd.read_sql(query, conn)
    conn.close()

    return df.to_dict(orient="records")


def get_yearly_data():
    conn = get_connection()

    query = """
        SELECT
            year,
            treatment_count,
            total_cost,
            average_cost
        FROM hospital_dw.vw_yearly_analysis
        ORDER BY year;
    """

    df = pd.read_sql(query, conn)
    conn.close()

    # Convert year to text so Plotly treats it as a category
    

    return df.to_dict(orient="records")