-- 1. Most common diseases
SELECT Medical_Condition, COUNT(*) AS total_count
FROM healthcare_final
GROUP BY Medical_Condition
ORDER BY total_count DESC
LIMIT 5;

-- 2. Average billing per condition
SELECT Medical_Condition, ROUND(AVG(Billing_Amount), 2) AS avg_bill
FROM healthcare_final
GROUP BY Medical_Condition
ORDER BY avg_bill DESC;

-- 3. Total revenue
SELECT ROUND(SUM(Billing_Amount), 2) AS total_revenue
FROM healthcare_final;

-- 4. Patients per condition
SELECT Medical_Condition, COUNT(*) AS patients
FROM healthcare_final
GROUP BY Medical_Condition
ORDER BY patients DESC;