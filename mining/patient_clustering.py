import pandas as pd
from sklearn.cluster import KMeans
from database.postgres import get_connection


def patient_clustering():

    conn = get_connection()

    query = """
        SELECT
            p.patient_id,
            p.age,
            COUNT(f.treatment_id) AS treatment_count,
            COALESCE(SUM(f.cost), 0) AS total_cost
        FROM hospital_dw.dim_patient p
        LEFT JOIN hospital_dw.fact_treatment f
            ON p.patient_key = f.patient_key
        GROUP BY p.patient_id, p.age
        ORDER BY p.patient_id;
    """

    df = pd.read_sql(query, conn)

    conn.close()

    if len(df) < 3:
        return df

    features = df[
        ["age", "treatment_count", "total_cost"]
    ].fillna(0)

    model = KMeans(
        n_clusters=3,
        random_state=42,
        n_init=10
    )

    df["cluster"] = model.fit_predict(features)

    return df


if __name__ == "__main__":

    result = patient_clustering()

    print("\n===== PATIENT CLUSTERING RESULTS =====\n")
    print(result.to_string(index=False))

    print("\n===== CLUSTER SUMMARY =====\n")

    summary = result.groupby("cluster").agg(
        patient_count=("patient_id", "count"),
        average_age=("age", "mean"),
        average_treatments=("treatment_count", "mean"),
        total_cost=("total_cost", "sum")
    ).round(2)

    print(summary)