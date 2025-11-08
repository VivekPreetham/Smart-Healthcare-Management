DELIMITER $$

CREATE PROCEDURE AddPatient(
	IN p_name VARCHAR(100),
	IN p_age INT,
	IN p_gender VARCHAR(10),
	IN p_phone VARCHAR(15),
	IN p_address VARCHAR(150)
)
BEGIN
	INSERT INTO patient (name, age, gender, phone, address)
		VALUES (p_name, p_age, p_gender, p_phone, p_address);
END$$

CREATE PROCEDURE GetAllPatients()
BEGIN
	SELECT * FROM patient ORDER BY patient_id;
END$$

CREATE PROCEDURE UpdatePatient(
	IN p_id INT,
	IN p_name VARCHAR(100),
	IN p_age INT,
	IN p_gender VARCHAR(10),
	IN p_phone VARCHAR(15),
	IN p_address VARCHAR(150)
)
BEGIN
	UPDATE patient
	SET name = p_name,
		age = p_age,
		gender = p_gender,
		phone = p_phone,
		address = p_address
	WHERE patient_id = p_id;
END$$

CREATE PROCEDURE DeletePatient(
	IN p_id INT
)
BEGIN
	DELETE FROM patient WHERE patient_id = p_id;
END$$

CREATE PROCEDURE SearchByGender(
	IN p_gender VARCHAR(10)
)
BEGIN
	SELECT * FROM patient WHERE gender = p_gender;
END$$

CREATE PROCEDURE GetPatientsByGender(
	IN p_gender VARCHAR(10)
)
BEGIN
	SELECT * FROM patient WHERE gender = p_gender ORDER BY name;
END$$

DELIMITER ;