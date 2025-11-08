USE smart_healthcare;

-- 1. List all doctors with their departments
SELECT 
    d.name AS doctor_name, 
    d.specialization, 
    dep.dept_name AS department
FROM 
    doctor d
JOIN 
    department dep ON d.dept_id = dep.dept_id
ORDER BY 
    dep.dept_name, d.name;

-- 2. Show appointments with patient and doctor details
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
    a.appointment_date;

-- 3. Show treatment and billing summary
SELECT 
    p.name AS patient_name, 
    t.diagnosis, 
    t.medicine, 
    b.total_amount, 
    b.billing_date
FROM 
    treatment t
JOIN 
    appointment a ON t.appointment_id = a.appointment_id
JOIN 
    patient p ON p.patient_id = a.patient_id
JOIN 
    billing b ON b.patient_id = p.patient_id
ORDER BY 
    b.billing_date DESC;