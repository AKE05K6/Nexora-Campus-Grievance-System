import os
from flask import Flask, request, redirect, url_for, session, jsonify
import mysql.connector

app = Flask(__name__)
app.secret_key = "nexora_secure_session_key_cvr"

# Centralized Database Connection Module
def get_db_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="yourpassword",
        database="nexora_db"
    )

@app.route('/')
def home():
    return "<h1>Nexora — CVR Grievance Portal Backend API</h1><p>Status: Active</p>"

@app.route('/login', methods=['POST'])
def login():
    """Handles secure role-based routing between access tiers"""
    email = request.form.get('email')
    password = request.form.get('password')
    
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM users WHERE email = %s", (email,))
    user = cursor.fetchone()
    cursor.close()
    conn.close()

    if user and user['password_hash'] == password:
        session['user_id'] = user['user_id']
        session['role'] = user['role']
        
        # Enforce structural dashboard routing
        if user['role'] == 'Admin':
            return redirect(url_for('admin_dashboard'))
        elif user['role'] == 'Faculty':
            return redirect(url_for('faculty_dashboard'))
        return redirect(url_for('student_dashboard'))
        
    return "Invalid Credentials", 401

@app.route('/submit_complaint', methods=['POST'])
def submit_complaint():
    """Processes dynamic forms and manages transaction state insertion"""
    if 'user_id' not in session or session['role'] != 'Student':
        return "Unauthorized action", 403

    title = request.form.get('title')
    description = request.form.get('description')
    department = request.form.get('department')

    conn = get_db_connection()
    cursor = conn.cursor()
    
    # Sub-second latency execution via target parameters
    query = "INSERT INTO complaints (student_id, title, description, department) VALUES (%s, %s, %s, %s)"
    cursor.execute(query, (session['user_id'], title, description, department))
    conn.commit()
    
    cursor.close()
    conn.close()
    return redirect(url_for('student_dashboard'))

@app.route('/api/tickets', methods=['GET'])
def get_tickets_api():
    """REST API endpoint for managing lifecycle ticket state transitions"""
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT ticket_id, title, department, status, created_at FROM complaints")
    tickets = cursor.fetchall()
    cursor.close()
    conn.close()
    return jsonify(tickets)

@app.route('/student_dashboard')
def student_dashboard(): return "Welcome to Student Portal"

@app.route('/faculty_dashboard')
def faculty_dashboard(): return "Welcome to Faculty Portal"

@app.route('/admin_dashboard')
def admin_dashboard(): return "Welcome to Admin Control Center"

if __name__ == '__main__':
    app.run(debug=True)
