# pyrefly: ignore [missing-import]
from flask import Flask, request, jsonify
from flask_cors import CORS
from database import db
from models import User, Appointment
from datetime import datetime
import os

app = Flask(__name__)
CORS(app)

# Configuración de base de datos SQLite (fácilmente migrable a MySQL cambiando la URI)
basedir = os.path.abspath(os.path.dirname(__file__))
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///' + os.path.join(basedir, 'clinic_v2.db')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)

with app.app_context():
    db.create_all()
    # Crear un médico por defecto si no existe
    if not User.query.filter_by(role='doctor').first():
        doc = User(name='Dr. House', email='doctor@clinic.com', role='doctor')
        doc.set_password('doctor123')
        db.session.add(doc)
        db.session.commit()
        print("Médico por defecto creado (doctor@clinic.com / doctor123)")

# --- RUTAS DE AUTENTICACIÓN ---

@app.route('/api/register', methods=['POST'])
def register():
    data = request.json
    name = data.get('name')
    email = data.get('email')
    password = data.get('password')
    role = data.get('role', 'patient')

    if not name or not email or not password:
        return jsonify({'error': 'Todos los campos son obligatorios'}), 400

    if User.query.filter_by(email=email).first():
        return jsonify({'error': 'El correo ya está registrado'}), 400

    new_user = User(name=name, email=email, role=role)
    new_user.set_password(password)
    db.session.add(new_user)
    db.session.commit()

    return jsonify({'message': 'Usuario registrado exitosamente', 'user': new_user.to_dict()}), 201

@app.route('/api/login', methods=['POST'])
def login():
    data = request.json
    email = data.get('email')
    password = data.get('password')

    user = User.query.filter_by(email=email).first()
    if user and user.check_password(password):
        return jsonify({'message': 'Login exitoso', 'user': user.to_dict()}), 200
    
    return jsonify({'error': 'Credenciales inválidas'}), 401

# --- RUTAS DE USUARIO ---

@app.route('/api/users/<int:user_id>', methods=['GET'])
def get_user(user_id):
    user = User.query.get(user_id)
    if not user:
        return jsonify({'error': 'Usuario no encontrado'}), 404
    return jsonify(user.to_dict()), 200

@app.route('/api/users/<int:user_id>', methods=['PUT'])
def update_user(user_id):
    data = request.json
    user = User.query.get(user_id)
    if not user:
        return jsonify({'error': 'Usuario no encontrado'}), 404

    if 'name' in data: user.name = data['name']
    if 'email' in data: user.email = data['email']
    if 'birth_date' in data: user.birth_date = data['birth_date']
    if 'birth_place' in data: user.birth_place = data['birth_place']
    if 'residence' in data: user.residence = data['residence']
    if 'marital_status' in data: user.marital_status = data['marital_status']
    if 'phone' in data: user.phone = data['phone']
    if 'additional_info' in data: user.additional_info = data['additional_info']

    db.session.commit()
    return jsonify({'message': 'Datos actualizados', 'user': user.to_dict()}), 200

# --- RUTAS DE CITAS ---

@app.route('/api/doctors', methods=['GET'])
def get_doctors():
    doctors = User.query.filter_by(role='doctor').all()
    return jsonify([doc.to_dict() for doc in doctors]), 200

@app.route('/api/appointments', methods=['POST'])
def create_appointment():
    data = request.json
    patient_id = data.get('patient_id')
    doctor_id = data.get('doctor_id')
    date_time_str = data.get('date_time')
    reason = data.get('reason')

    if not all([patient_id, doctor_id, date_time_str, reason]):
        return jsonify({'error': 'Faltan datos'}), 400

    try:
        date_time = datetime.strptime(date_time_str, '%Y-%m-%dT%H:%M')
    except ValueError:
        return jsonify({'error': 'Formato de fecha inválido. Usa YYYY-MM-DDTHH:MM'}), 400

    new_app = Appointment(
        patient_id=patient_id,
        doctor_id=doctor_id,
        date_time=date_time,
        reason=reason
    )
    db.session.add(new_app)
    db.session.commit()

    return jsonify({'message': 'Cita agendada', 'appointment': new_app.to_dict()}), 201

@app.route('/api/appointments/patient/<int:patient_id>', methods=['GET'])
def get_patient_appointments(patient_id):
    appointments = Appointment.query.filter_by(patient_id=patient_id).order_by(Appointment.date_time).all()
    return jsonify([app.to_dict() for app in appointments]), 200

@app.route('/api/appointments/doctor/<int:doctor_id>', methods=['GET'])
def get_doctor_appointments(doctor_id):
    appointments = Appointment.query.filter_by(doctor_id=doctor_id).order_by(Appointment.date_time).all()
    return jsonify([app.to_dict() for app in appointments]), 200

@app.route('/api/appointments/<int:app_id>/cancel', methods=['PUT'])
def cancel_appointment(app_id):
    appointment = Appointment.query.get(app_id)
    if not appointment:
        return jsonify({'error': 'Cita no encontrada'}), 404

    appointment.status = 'cancelled'
    db.session.commit()
    return jsonify({'message': 'Cita cancelada', 'appointment': appointment.to_dict()}), 200

@app.route('/api/appointments/<int:app_id>', methods=['PUT'])
def update_appointment(app_id):
    data = request.json
    appointment = Appointment.query.get(app_id)
    if not appointment:
        return jsonify({'error': 'Cita no encontrada'}), 404

    if 'status' in data:
        appointment.status = data['status']
    if 'symptoms' in data:
        appointment.symptoms = data['symptoms']
    if 'diagnosis' in data:
        appointment.diagnosis = data['diagnosis']
    if 'prescription' in data:
        appointment.prescription = data['prescription']
    if 'additional_notes' in data:
        appointment.additional_notes = data['additional_notes']

    db.session.commit()
    return jsonify({'message': 'Cita actualizada', 'appointment': appointment.to_dict()}), 200

if __name__ == '__main__':
    app.run(debug=True, port=5000)
