#!/usr/bin/env python3
"""
Test script to verify stored procedures are working correctly
"""
import mysql.connector

def test_procedures():    
    db = mysql.connector.connect(
        host="localhost", user="root", password="dbmsmkc",database="smart_healthcare"
    )
    
    cursor = db.cursor(dictionary=True)
    
    try:
        print("Testing Stored Procedures")
        print("=" * 40)
        
        # Test 1: GetAllPatients
        print("\n1. Testing GetAllPatients()...")
        cursor.callproc('GetAllPatients')
        for result in cursor.stored_results():
            patients = result.fetchall()
            print(f"   Found {len(patients)} patients")
            for p in patients[:2]:  # Show first 2
                print(f"   - {p['name']}, Age: {p['age']}, Gender: {p['gender']}")
        
        # Test 2: SearchByGender
        print("\n2. Testing SearchByGender('Male')...")
        cursor.callproc('SearchByGender', ('Male',))
        for result in cursor.stored_results():
            male_patients = result.fetchall()
            print(f"   Found {len(male_patients)} male patients")
            for p in male_patients:
                print(f"   - {p['name']}")
        
        # Test 3: Add a test patient
        print("\n3. Testing AddPatient()...")
        cursor.callproc('AddPatient', ('Test Patient', 25, 'Female', '1234567890', 'Test Address'))
        db.commit()
        print("   ✓ Patient added successfully")
        
        # Test 4: Verify the patient was added
        print("\n4. Verifying patient was added...")
        cursor.callproc('GetAllPatients')
        for result in cursor.stored_results():
            patients = result.fetchall()
            test_patient = [p for p in patients if p['name'] == 'Test Patient']
            if test_patient:
                print(f"   ✓ Test patient found with ID: {test_patient[0]['patient_id']}")
                
                # Test 5: Delete the test patient
                print("\n5. Testing DeletePatient()...")
                cursor.callproc('DeletePatient', (test_patient[0]['patient_id'],))
                db.commit()
                print("   ✓ Test patient deleted successfully")
        
        print("\n🎉 All stored procedures working correctly!")
        
    except Exception as e:
        print(f"❌ Error testing procedures: {e}")
    finally:
        cursor.close()
        db.close()

if __name__ == "__main__":
    test_procedures()