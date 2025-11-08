USE smart_healthcare;

-- CHECK DATABASE STRUCTURE
SHOW TABLES;

-- DISPLAY DATA FROM ALL TABLES
SELECT * FROM patient;
SELECT * FROM doctor;
SELECT * FROM department;
SELECT * FROM appointment;
SELECT * FROM treatment;
SELECT * FROM billing;
SELECT * FROM log_table;

-- VIEW OUTPUT
SELECT * FROM patient_treatment_summary;

-- SHOW APPOINTMENT DETAILS
--    Displays which patient met which doctor and when
SELECT 
    a.appointment_id, 
    p.name AS patient_name, 
    d.name AS doctor_name, 
    a.appointment_date, 
    a.reason
FROM 
    appointment a 
JOIN 
    patient p ON p.patient_id = a.patient_id
JOIN 
    doctor d ON d.doctor_id = a.doctor_id
ORDER BY 
    a.appointment_date DESC;

-- DEPARTMENT-WISE REVENUE ANALYSIS
--    Calculates total billing amount generated per department
SELECT 
    dep.dept_name AS department,
    SUM(b.total_amount) AS total_revenue
FROM 
    billing b
JOIN 
    patient p ON p.patient_id = b.patient_id
JOIN 
    appointment a ON a.patient_id = p.patient_id
JOIN 
    doctor d ON d.doctor_id = a.doctor_id
JOIN 
    department dep ON dep.dept_id = d.dept_id
GROUP BY 
    dep.dept_name
ORDER BY 
    total_revenue DESC;

-- TOP PERFORMING DOCTORS
SELECT 
    d.name AS doctor_name,
    dep.dept_name AS department,
    COUNT(a.appointment_id) AS total_appointments,
    SUM(t.cost) AS total_treatment_cost
FROM 
    doctor d
JOIN 
    department dep ON dep.dept_id = d.dept_id
JOIN 
    appointment a ON a.doctor_id = d.doctor_id
JOIN 
    treatment t ON t.appointment_id = a.appointment_id
GROUP BY 
    d.doctor_id, dep.dept_name
ORDER BY 
    total_treatment_cost DESC;

-- PATIENT BILLING SUMMARY 
SELECT 
    p.name AS patient_name,
    SUM(b.total_amount) AS total_spent,
    COUNT(a.appointment_id) AS total_visits
FROM 
    patient p
JOIN 
    billing b ON p.patient_id = b.patient_id
JOIN 
    appointment a ON p.patient_id = a.patient_id
GROUP BY 
    p.name
ORDER BY 
    total_spent DESC;
