import mysql.connector
import os
import sys

def execute_sql_file(cursor, filepath):
    """Execute SQL commands from a file"""
    print(f"Executing {filepath}...")
    
    with open(filepath, 'r', encoding='utf-8') as file:
        sql_content = file.read()
    
    # Split by semicolon but handle DELIMITER changes
    commands = []
    current_command = ""
    delimiter = ";"
    
    for line in sql_content.split('\n'):
        line = line.strip()
        
        # Handle DELIMITER changes
        if line.startswith('DELIMITER'):
            delimiter = line.split()[1]
            continue
            
        current_command += line + "\n"
        
        if line.endswith(delimiter) and delimiter != "//":
            # Remove the delimiter and execute
            command = current_command.replace(delimiter, "").strip()
            if command:
                commands.append(command)
            current_command = ""
        elif delimiter == "//" and line == "//":
            # For stored procedures with // delimiter
            command = current_command.replace("//", "").strip()
            if command:
                commands.append(command)
            current_command = ""
    
    # Execute each command
    for command in commands:
        if command.strip():
            try:
                cursor.execute(command)
                print(f"✓ Executed command successfully")
            except Exception as e:
                print(f"✗ Error executing command: {e}")
                print(f"Command: {command[:100]}...")

def setup_database():    
    try:
        db = mysql.connector.connect(
            host="localhost",
            user="root",
            password="dbmsmkc"
        )
        cursor = db.cursor()
        print("Connected to MySQL server")
    except Exception as e:
        print(f"Error connecting to MySQL: {e}")
        return False
    
    try:
        sql_files = [
            "database_sql/1_create_database.sql",
            "database_sql/2_create_tables.sql",
            "database_sql/3_insert_data.sql",
            "database_sql/5_views_triggers.sql"
        ]
        
        # Execute each SQL file
        for sql_file in sql_files:
            if os.path.exists(sql_file):
                execute_sql_file(cursor, sql_file)
                db.commit()
            else:
                print(f"Warning: {sql_file} not found")
        
        print("Creating updated stored procedures...")
        
        cursor.execute("USE smart_healthcare")
        
        procedures_to_drop = [
            "AddPatient", "GetAllPatients", "UpdatePatient", 
            "DeletePatient", "SearchByGender", "GetPatientsByGender"
        ]
        
        for proc in procedures_to_drop:
            try:
                cursor.execute(f"DROP PROCEDURE IF EXISTS {proc}")
            except:
                pass
        
        procedures = [
            """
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
            END
            """,
            
            """
            CREATE PROCEDURE GetAllPatients()
            BEGIN 
                SELECT * FROM patient ORDER BY patient_id;
            END
            """,
            
            """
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
            END
            """,
            
            """
            CREATE PROCEDURE DeletePatient(
                IN p_id INT
            )
            BEGIN
                DELETE FROM patient WHERE patient_id = p_id;
            END
            """,
            
            """
            CREATE PROCEDURE SearchByGender(
                IN p_gender VARCHAR(10)
            )
            BEGIN
                SELECT * FROM patient WHERE gender = p_gender;
            END
            """,
            
            """
            CREATE PROCEDURE GetPatientsByGender(
                IN p_gender VARCHAR(10)
            )
            BEGIN
                SELECT * FROM patient WHERE gender = p_gender ORDER BY name;
            END
            """
        ]
        
        for procedure in procedures:
            cursor.execute(procedure)
            print("✓ Created stored procedure")
        
        db.commit()
        print("\n🎉 Database setup completed successfully!")
        
        # Verify setup
        cursor.execute("SHOW TABLES")
        tables = cursor.fetchall()
        print(f"\nTables created: {len(tables)}")
        for table in tables:
            print(f"  - {table[0]}")
        
        cursor.execute("SHOW PROCEDURE STATUS WHERE Db = 'smart_healthcare'")
        procedures = cursor.fetchall()
        print(f"\nStored procedures created: {len(procedures)}")
        for proc in procedures:
            print(f"  - {proc[1]}")
        
        return True
        
    except Exception as e:
        print(f"Error setting up database: {e}")
        db.rollback()
        return False
    finally:
        cursor.close()
        db.close()

if __name__ == "__main__":
    print("Smart Healthcare Database Setup")
    print("=" * 40)
    
    if setup_database():
        print("\n✅ Setup completed! You can now run your Flask app.")
    else:
        print("\n❌ Setup failed. Please check the errors above.")
        sys.exit(1)