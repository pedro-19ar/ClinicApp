
from database import db
from datetime import datetime
# pyrefly: ignore [missing-import]
from werkzeug.security import generate_password_hash, check_password_hash

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(256), nullable=False)
    role = db.Column(db.String(20), nullable=False, default='patient') # 'patient' or 'doctor'
    
    # Nuevos campos de datos personales
    birth_date = db.Column(db.String(20), nullable=True)
    birth_place = db.Column(db.String(100), nullable=True)
    residence = db.Column(db.String(150), nullable=True)
    marital_status = db.Column(db.String(50), nullable=True)
    phone = db.Column(db.String(20), nullable=True)
    additional_info = db.Column(db.Text, nullable=True)
    
    def set_password(self, password):
        self.password_hash = generate_password_hash(password)
        
    def check_password(self, password):
        return check_password_hash(self.password_hash, password)
        
    def to_dict(self):
        return {
            'id': self.id,
            'name': self.name,
            'email': self.email,
            'role': self.role,
            'birth_date': self.birth_date,
            'birth_place': self.birth_place,
            'residence': self.residence,
            'marital_status': self.marital_status,
            'phone': self.phone,
            'additional_info': self.additional_info
        }

class Appointment(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    patient_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    doctor_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=True)
    date_time = db.Column(db.DateTime, nullable=False)
    reason = db.Column(db.String(255), nullable=False)
    status = db.Column(db.String(20), nullable=False, default='scheduled') # scheduled, cancelled, completed
    symptoms = db.Column(db.Text, nullable=True)
    diagnosis = db.Column(db.Text, nullable=True)
    prescription = db.Column(db.Text, nullable=True)
    additional_notes = db.Column(db.Text, nullable=True)
    
    patient = db.relationship('User', foreign_keys=[patient_id], backref='my_appointments')
    doctor = db.relationship('User', foreign_keys=[doctor_id], backref='assigned_appointments')

    def to_dict(self):
        return {
            'id': self.id,
            'patient_id': self.patient_id,
            'patient_name': self.patient.name if self.patient else 'N/A',
            'doctor_id': self.doctor_id,
            'doctor_name': self.doctor.name if self.doctor else 'N/A',
            'date_time': self.date_time.strftime('%Y-%m-%d %H:%M'),
            'reason': self.reason,
            'status': self.status,
            'symptoms': self.symptoms,
            'diagnosis': self.diagnosis,
            'prescription': self.prescription,
            'additional_notes': self.additional_notes
        }
