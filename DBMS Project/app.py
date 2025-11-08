from flask import Flask, render_template, request, redirect, url_for
import mysql.connector

app = Flask(__name__)

# ---------- Configure DB connection ----------
db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="dbmsmkc",               
    database="smart_healthcare"
)

# ---------- Helpers ----------
def call_proc_fetch(proc_name, args=None):
    """Call stored procedure and return fetched rows (list of dicts)."""
    cursor = db.cursor(dictionary=True)
    try:
        if args is None:
            cursor.callproc(proc_name)
        else:
            cursor.callproc(proc_name, args)
        rows = []
        # stored_results() yields result sets returned by the procedure
        for result in cursor.stored_results():
            rows = result.fetchall()
        # Commit for procedures that modify data
        db.commit()
        return rows
    finally:
        cursor.close()

def exec_query_fetch(sql, params=None):
    cursor = db.cursor(dictionary=True)
    try:
        cursor.execute(sql, params or ())
        return cursor.fetchall()
    finally:
        cursor.close()

def exec_query_commit(sql, params=None):
    cursor = db.cursor()
    try:
        cursor.execute(sql, params or ())
        db.commit()
        return cursor.lastrowid
    finally:
        cursor.close()

# ---------- Routes: Patients ----------
@app.route('/')
def index():
    # Use stored procedure to get all patients
    try:
        patients = call_proc_fetch('GetAllPatients')
        print(f"Found {len(patients)} patients in database")  # Debug output
        return render_template('index.html', patients=patients)
    except Exception as e:
        print(f"Database error: {e}")
        return f"Database connection error: {e}", 500

@app.route('/patients/add', methods=['GET', 'POST'])
def add_patient():
    if request.method == 'POST':
        name = request.form.get('name').strip()
        age = int(request.form.get('age') or 0)
        gender = request.form.get('gender') or 'Other'
        phone = request.form.get('phone') or ''
        address = request.form.get('address') or ''

        # Use stored procedure to add patient
        call_proc_fetch('AddPatient', (name, age, gender, phone, address))
        return redirect(url_for('index'))
    return render_template('add_patient.html')

@app.route('/patients/edit/<int:patient_id>', methods=['GET', 'POST'])
def edit_patient(patient_id):
    if request.method == 'POST':
        name = request.form.get('name').strip()
        age = int(request.form.get('age') or 0)
        gender = request.form.get('gender') or 'Other'
        phone = request.form.get('phone') or ''
        address = request.form.get('address') or ''

        # Use stored procedure to update patient
        call_proc_fetch('UpdatePatient', (patient_id, name, age, gender, phone, address))
        return redirect(url_for('index'))

    # GET -> fetch patient
    patient = exec_query_fetch("SELECT * FROM patient WHERE patient_id=%s", (patient_id,))
    patient = patient[0] if patient else None
    if not patient:
        return "Patient not found", 404
    return render_template('edit_patient.html', p=patient)

@app.route('/patients/delete/<int:patient_id>', methods=['POST'])
def delete_patient(patient_id):
    # Use stored procedure to delete patient
    call_proc_fetch('DeletePatient', (patient_id,))
    return redirect(url_for('index'))

# ---------- Routes: Search ----------
@app.route('/patients/search', methods=['GET', 'POST'])
def search_patients():
    results = []
    query = ""
    if request.method == 'POST':
        # two search modes: name (SQL) and gender (stored proc)
        mode = request.form.get('mode')
        if mode == 'name':
            query = request.form.get('q','').strip()
            if query:
                likeq = f"%{query}%"
                results = exec_query_fetch("SELECT * FROM patient WHERE name LIKE %s", (likeq,))
        else:
            # gender search using stored procedure
            gender = request.form.get('gender')
            if gender:
                results = call_proc_fetch('SearchByGender', (gender,))
    return render_template('search.html', results=results, q=query)

# ---------- Routes: Appointments ----------
@app.route('/appointments')
def appointments():
    rows = exec_query_fetch(
        """SELECT a.appointment_id, p.patient_id, p.name AS patient_name, d.doctor_id, d.name AS doctor_name,
                  a.appointment_date, a.reason
           FROM appointment a
           JOIN patient p ON a.patient_id = p.patient_id
           LEFT JOIN doctor d ON a.doctor_id = d.doctor_id
           ORDER BY a.appointment_date DESC"""
    )
    return render_template('appointments.html', appointments=rows)

@app.route('/appointments/add', methods=['GET','POST'])
def add_appointment():
    if request.method == 'POST':
        patient_id = int(request.form.get('patient_id'))
        doctor_id = int(request.form.get('doctor_id') or 0) or None
        appointment_date = request.form.get('appointment_date')
        reason = request.form.get('reason') or ''
        exec_query_commit(
            "INSERT INTO appointment (patient_id, doctor_id, appointment_date, reason) VALUES (%s,%s,%s,%s)",
            (patient_id, doctor_id, appointment_date, reason)
        )
        return redirect(url_for('appointments'))

    patients = exec_query_fetch("SELECT patient_id, name FROM patient ORDER BY name")
    doctors = exec_query_fetch("SELECT doctor_id, name FROM doctor ORDER BY name")
    return render_template('add_appointment.html', patients=patients, doctors=doctors)

# ---------- Routes: Treatments ----------
@app.route('/treatments')
def treatments():
    rows = exec_query_fetch(
        """SELECT t.treatment_id, t.diagnosis, t.medicine, t.cost, a.appointment_id, a.appointment_date,
                  p.patient_id, p.name AS patient_name, d.name AS doctor_name
           FROM treatment t
           JOIN appointment a ON t.appointment_id = a.appointment_id
           JOIN patient p ON a.patient_id = p.patient_id
           LEFT JOIN doctor d ON a.doctor_id = d.doctor_id
           ORDER BY a.appointment_date DESC"""
    )
    return render_template('treatments.html', treatments=rows)

@app.route('/treatments/add', methods=['GET','POST'])
def add_treatment():
    if request.method == 'POST':
        appointment_id = int(request.form.get('appointment_id'))
        diagnosis = request.form.get('diagnosis') or ''
        medicine = request.form.get('medicine') or ''
        cost = float(request.form.get('cost') or 0.0)
        exec_query_commit(
            "INSERT INTO treatment (appointment_id, diagnosis, medicine, cost) VALUES (%s,%s,%s,%s)",
            (appointment_id, diagnosis, medicine, cost)
        )
        return redirect(url_for('treatments'))

    appointments = exec_query_fetch(
        "SELECT a.appointment_id, p.name AS patient_name, a.appointment_date FROM appointment a JOIN patient p ON a.patient_id = p.patient_id ORDER BY a.appointment_date DESC"
    )
    return render_template('add_treatment.html', appointments=appointments)

# ---------- Routes: Billing ----------
@app.route('/billing')
def billing():
    rows = exec_query_fetch(
        "SELECT b.billing_id, p.patient_id, p.name AS patient_name, b.total_amount, b.billing_date, 'Pending' AS payment_status FROM billing b JOIN patient p ON b.patient_id = p.patient_id ORDER BY b.billing_date DESC"
    )
    return render_template('billing.html', bills=rows)

@app.route('/billing/generate/<int:patient_id>', methods=['POST'])
def generate_bill(patient_id):
    # Compute SUM of treatments for that patient across appointments
    row = exec_query_fetch(
        """SELECT COALESCE(SUM(t.cost),0) AS total
           FROM treatment t
           JOIN appointment a ON t.appointment_id = a.appointment_id
           WHERE a.patient_id = %s""",
        (patient_id,)
    )
    total = row[0]['total'] if row else 0.0
    # Insert into billing (atomic simple transaction)
    exec_query_commit("INSERT INTO billing (patient_id, total_amount, billing_date) VALUES (%s,%s,CURDATE())", (patient_id, total))
    return redirect(url_for('billing'))

@app.route('/billing/history/<int:patient_id>')
def billing_history(patient_id):
    rows = exec_query_fetch("SELECT * FROM billing WHERE patient_id = %s ORDER BY billing_date DESC", (patient_id,))
    return render_template('billing_history.html', bills=rows)


# ---------- Routes: App helpers ----------
@app.route('/appointments/view/<int:patient_id>')
def appointment_history(patient_id):
    rows = exec_query_fetch(
        """SELECT a.appointment_id, a.appointment_date, a.reason, d.name AS doctor_name
           FROM appointment a
           LEFT JOIN doctor d ON a.doctor_id = d.doctor_id
           WHERE a.patient_id = %s
           ORDER BY a.appointment_date DESC""",
        (patient_id,)
    )
    return render_template('appointment_history.html', appointments=rows, patient_id=patient_id)

@app.route('/billing/total/<int:patient_id>')
def total_billing(patient_id):
    rows = exec_query_fetch(
        "SELECT SUM(total_amount) AS total_amount FROM billing WHERE patient_id = %s",
        (patient_id,)
    )
    total = rows[0] if rows else {'total_amount': 0}
    return render_template('total_billing.html', total=total)

# ---------- Run ----------
if __name__ == '__main__':
    app.run(debug=True)
