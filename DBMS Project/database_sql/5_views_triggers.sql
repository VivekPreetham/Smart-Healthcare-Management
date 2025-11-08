USE smart_healthcare;

-- 1️ CREATE OR REPLACE VIEW: patient_treatment_summary
--    Combines Patient, Doctor, Appointment & Treatment data
CREATE OR REPLACE VIEW patient_treatment_summary AS
SELECT 
    p.name AS patient_name, 
    d.name AS doctor_name, 
    t.diagnosis, 
    t.medicine, 
    t.cost,
    a.appointment_date
FROM 
    treatment t
JOIN 
    appointment a ON a.appointment_id = t.appointment_id
JOIN 
    patient p ON p.patient_id = a.patient_id
JOIN 
    doctor d ON d.doctor_id = a.doctor_id
ORDER BY 
    a.appointment_date DESC;

-- 2️ TRIGGER: after_appointment_insert
--    Logs every new appointment creation automatically
DELIMITER //

CREATE TRIGGER after_appointment_insert
AFTER INSERT ON appointment
FOR EACH ROW
BEGIN
    INSERT INTO log_table (message)
    VALUES (
        CONCAT(
            'New appointment created for Patient ID: ', NEW.patient_id,
            ', Doctor ID: ', NEW.doctor_id,
            ', Date: ', NEW.appointment_date
        )
    );
END;
//

DELIMITER ;
