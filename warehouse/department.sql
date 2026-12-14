-- Department-wise Analysis

SELECT
    p.department,
    COUNT(*) AS total_treatments,
    SUM(f.cost) AS total_cost,
    ROUND(AVG(f.cost), 2) AS average_cost
FROM fact_treatment f
JOIN dim_patient p
    ON f.patient_id = p.patient_id
GROUP BY p.department
ORDER BY total_treatments DESC;