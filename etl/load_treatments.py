import psycopg2
import pandas as pd

# Connect to PostgreSQL
conn = psycopg2.connect(
    host="localhost",
    database="hospital_dw",
    user="postgres",
    password="suba2006"
)

cursor = conn.cursor()

print("✅ Connected to PostgreSQL!")
print("📊 Database: hospital_dw")


def load_treatments():

    df = pd.read_csv("data/treatments.csv")

    # Use the actual CSV column: treatment
    treatment_data = df[["treatment", "department"]].drop_duplicates()

    for _, row in treatment_data.iterrows():

        cursor.execute("""
            INSERT INTO hospital_dw.dim_treatment
            (treatment_type, department)
            VALUES (%s, %s)
        """, (
            row["treatment"],
            row["department"]
        ))

    conn.commit()

    print(f"✅ Loaded {len(treatment_data)} treatment combinations into dim_treatment")


load_treatments()

cursor.close()
conn.close()

print("🎉 Treatment data loaded successfully!")