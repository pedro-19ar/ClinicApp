// Configuración Global
const API_URL = 'https://pedro19ar.pythonanywhere.com/api'
// En producción cambiar a: const API_URL = 'https://tu_usuario.pythonanywhere.com/api';

window.app = {
    async request(endpoint, method = 'GET', body = null) {
        const options = {
            method,
            headers: {
                'Content-Type': 'application/json'
            }
        };
        if (body) {
            options.body = JSON.stringify(body);
        }

        try {
            const res = await fetch(`${API_URL}${endpoint}`, options);
            const data = await res.json();
            if (!res.ok) {
                alert(data.error || 'Ocurrió un error');
                return null;
            }
            return data;
        } catch (error) {
            console.error('Error de red:', error);
            alert('Error de conexión con el servidor. Verifica que el backend esté ejecutándose.');
            return null;
        }
    },

    async login(email, password) {
        const data = await this.request('/login', 'POST', { email, password });
        if (data && data.user) {
            localStorage.setItem('clinic_user', JSON.stringify(data.user));
            this.redirectUser(data.user.role);
        }
    },

    async register(name, email, password, role) {
        const data = await this.request('/register', 'POST', { name, email, password, role });
        if (data && data.user) {
            alert('Registro exitoso. Iniciando sesión...');
            localStorage.setItem('clinic_user', JSON.stringify(data.user));
            this.redirectUser(data.user.role);
        }
    },

    logout() {
        localStorage.removeItem('clinic_user');
        window.location.href = 'index.html';
    },

    redirectUser(role) {
        if (role === 'patient') {
            window.location.href = 'patient.html';
        } else if (role === 'doctor') {
            window.location.href = 'doctor.html';
        }
    },

    async getUser(user_id) {
        return await this.request(`/users/${user_id}`);
    },

    async updateUser(user_id, data) {
        return await this.request(`/users/${user_id}`, 'PUT', data);
    },

    async getDoctors() {
        return await this.request('/doctors') || [];
    },

    async bookAppointment(patient_id, doctor_id, date_time, reason) {
        return await this.request('/appointments', 'POST', {
            patient_id, doctor_id, date_time, reason
        });
    },

    async getPatientAppointments(patient_id) {
        return await this.request(`/appointments/patient/${patient_id}`) || [];
    },

    async getDoctorAppointments(doctor_id) {
        return await this.request(`/appointments/doctor/${doctor_id}`) || [];
    },

    async cancelAppointment(app_id) {
        return await this.request(`/appointments/${app_id}/cancel`, 'PUT');
    },

    async updateAppointment(app_id, data) {
        return await this.request(`/appointments/${app_id}`, 'PUT', data);
    }
};

// Redirección si ya hay sesión al entrar al index
if (window.location.pathname.endsWith('index.html') || window.location.pathname.endsWith('/')) {
    const user = JSON.parse(localStorage.getItem('clinic_user'));
    if (user) {
        window.app.redirectUser(user.role);
    }
}
