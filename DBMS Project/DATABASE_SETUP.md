# Database Setup Using SQL Files

This project now uses the `database_sql` folder for all database operations.

## Quick Start

1. **Setup the database:**
   ```bash
   python setup_database.py
   ```

2. **Run the Flask app:**
   ```bash
   python app.py
   ```

## What Changed

### ✅ Now Using SQL Files
- **Database creation**: `database_sql/1_create_database.sql`
- **Table structure**: `database_sql/2_create_tables.sql`
- **Sample data**: `database_sql/3_insert_data.sql`
- **Views & triggers**: `database_sql/5_views_triggers.sql`
- **Updated stored procedures**: Created automatically by setup script

### ✅ Flask App Updates
- Uses stored procedures for patient operations:
  - `GetAllPatients()` - List all patients
  - `AddPatient()` - Add new patient
  - `UpdatePatient()` - Update patient details
  - `DeletePatient()` - Delete patient
  - `SearchByGender()` - Search patients by gender

## File Structure

```
database_sql/
├── 1_create_database.sql     # Creates smart_healthcare database
├── 2_create_tables.sql       # Creates all tables with proper relationships
├── 3_insert_data.sql         # Sample data insertion
├── 4_queries.sql             # Useful queries for testing
├── 5_views_triggers.sql      # Views and triggers
├── 6_demo_queries.sql        # Demo queries
├── 7_stored_procedures.sql   # Original procedures (updated by setup)
└── smart_healthcare_export.sql # Full database export
```

## Database Schema

### Tables Created:
- `department` - Medical departments
- `patient` - Patient information
- `doctor` - Doctor details with department links
- `appointment` - Patient-doctor appointments
- `treatment` - Treatment records linked to appointments
- `billing` - Patient billing information
- `log_table` - System logs (used by triggers)

### Views Created:
- `patient_treatment_summary` - Combined patient, doctor, and treatment data

### Triggers:
- `after_appointment_insert` - Logs new appointments automatically

## Stored Procedures

The setup script creates these procedures that match your table structure:

- `AddPatient(name, age, gender, phone, address)`
- `GetAllPatients()`
- `UpdatePatient(id, name, age, gender, phone, address)`
- `DeletePatient(id)`
- `SearchByGender(gender)`
- `GetPatientsByGender(gender)`

## Benefits

1. **Organized Structure**: All database logic in SQL files
2. **Version Control**: Database schema changes tracked in Git
3. **Reusable**: Easy to recreate database on different environments
4. **Professional**: Follows database development best practices
5. **Maintainable**: Clear separation between app logic and database structure

## Troubleshooting

If you encounter issues:

1. **Check MySQL connection**: Ensure MySQL is running and credentials are correct
2. **Verify SQL files**: Make sure all files in `database_sql/` folder exist
3. **Run setup again**: `python setup_database.py` is safe to run multiple times
4. **Check logs**: The setup script provides detailed output for debugging

## Legacy Files

- `populate_database.py` - Now redirects to `setup_database.py`
- Original hardcoded data insertion replaced with SQL file approach