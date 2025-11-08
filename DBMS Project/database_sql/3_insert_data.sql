USE smart_healthcare;

-- 1. Department Data
INSERT INTO department (dept_name) VALUES 
('Cardiology'),
('Dermatology'),
('Neurology');

-- 2. Doctor Data
INSERT INTO doctor (name, specialization, experience, dept_id) VALUES
('Dr. Amit Verma', 'Cardiologist', 12, 1),
('Dr. Sneha Iyer', 'Dermatologist', 8, 2),
('Dr. Karan Patel', 'Neurologist', 15, 3);

-- 3. Patient Data
INSERT INTO patient (name, age, gender, phone, address) VALUES
('Rahul Mehta', 30, 'Male', '9876543210', 'Delhi'),
('Priya Sharma', 25, 'Female', '9876501234', 'Mumbai'),
('Arjun Rao', 45, 'Male', '9876554321', 'Bangalore');

-- 4. Appointment Data
INSERT INTO appointment (patient_id, doctor_id, appointment_date, reason) VALUES
(1, 1, '2025-10-05', 'Chest Pain'),
(2, 2, '2025-10-06', 'Skin Rash'),
(3, 3, '2025-10-07', 'Headache');

-- 5. Treatment Data
INSERT INTO treatment (appointment_id, diagnosis, medicine, cost) VALUES
(1, 'Angina', 'Nitroglycerin', 1200.00),
(2, 'Allergy', 'Cetirizine', 300.00),
(3, 'Migraine', 'Sumatriptan', 800.00);

-- 6. Billing Data
INSERT INTO billing (patient_id, total_amount, billing_date) VALUES
(1, 1200.00, '2025-10-05'),
(2, 300.00, '2025-10-06'),
(3, 800.00, '2025-10-07');