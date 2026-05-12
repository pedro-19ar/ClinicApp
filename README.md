# ClinicApp - Sistema de Gestión Hospitalaria 🏥

ClinicApp es una aplicación web *Full-Stack* moderna diseñada para gestionar citas médicas y expedientes clínicos de forma eficiente. Con una interfaz profesional basada en *Glassmorphism* y modo oscuro, la plataforma conecta a pacientes y médicos a través de flujos de trabajo intuitivos.

## 🚀 Características Principales

### Para Pacientes 🧑‍⚕️
*   **Autenticación:** Creación de cuenta e inicio de sesión.
*   **Perfil Personal:** Formulario detallado para registrar y actualizar datos personales, estado civil, residencia e historial médico/alergias.
*   **Gestión de Citas:** Agendar nuevas citas seleccionando el médico y el motivo de consulta. Cancelar citas programadas.
*   **Historial Médico:** Visualización de citas completadas y acceso a un reporte médico detallado (diagnóstico, síntomas, recetas) emitido por el doctor.

### Para Médicos 🩺
*   **Panel de Trabajo:** Visualización en tiempo real de las citas asignadas (próximas y completadas).
*   **Consulta Médica Profesional:** Al atender a un paciente, el médico accede a un formulario especializado para registrar:
    *   Síntomas reportados.
    *   Diagnóstico.
    *   Receta médica / Tratamiento.
    *   Notas adicionales.
*   **Ficha del Paciente:** Acceso directo al perfil personal y antecedentes del paciente directamente desde la vista de consulta.

---

## 🏗️ Arquitectura del Proyecto

El proyecto está diseñado bajo una arquitectura desacoplada (Frontend y Backend separados) lista para producción.

*   **Frontend:** HTML5, CSS3 Moderno (Vanilla), JavaScript. Consumo de API mediante `fetch`. (Desplegado vía GitHub Pages).
*   **Backend:** Python 3, Flask, Flask-SQLAlchemy, Flask-CORS. (Desplegado en PythonAnywhere).
*   **Base de Datos:** SQLite (`clinic_v2.db`).
*   **CI/CD:** GitHub Actions configurado (`deploy.yml`) para el despliegue automático del frontend en cada *push*.

### Estructura de Directorios

```text
ClinicApp/
├── .github/
│   └── workflows/
│       └── deploy.yml          # Configuración de GitHub Actions para despliegue
├── backend/
│   ├── app.py                  # Servidor Flask y Endpoints API
│   ├── database.py             # Instancia de SQLAlchemy
│   ├── models.py               # Modelos de BD (User, Appointment)
│   └── requirements.txt        # Dependencias de Python
└── frontend/
    ├── css/
    │   └── style.css           # Sistema de diseño global (Variables, Glassmorphism)
    ├── js/
    │   └── app.js              # Lógica de consumo de la API REST
    ├── doctor.html             # Interfaz del Médico
    ├── patient.html            # Interfaz del Paciente
    └── index.html              # Landing Page / Login / Registro
```

---

## 💻 Instalación y Ejecución Local

Sigue estos pasos para correr el proyecto en tu entorno de desarrollo local.

### 1. Clonar el repositorio
```bash
git clone https://github.com/tu-usuario/ClinicApp.git
cd ClinicApp
```

### 2. Levantar el Backend (Servidor Flask)
Abre una terminal y navega a la carpeta del backend:
```bash
cd backend
pip install -r requirements.txt
python app.py
```
*El servidor backend estará corriendo en `http://127.0.0.1:5000`. La base de datos `clinic_v2.db` se creará automáticamente la primera vez que se ejecute.*

### 3. Levantar el Frontend (Cliente Web)
Abre una **nueva** terminal y navega a la carpeta del frontend. Puedes usar Python para crear un servidor web estático:
```bash
cd frontend
python -m http.server 8000
```
*Visita `http://localhost:8000` en tu navegador. Recuerda asegurarte de que `API_URL` en `frontend/js/app.js` apunte a `http://127.0.0.1:5000/api` para pruebas locales.*

---

## ☁️ Despliegue en Producción

*   **Frontend:** El código de la carpeta `frontend/` se sube automáticamente a GitHub Pages utilizando GitHub Actions cada vez que haces un `push` a la rama `main`.
*   **Backend:** Alojado en **PythonAnywhere**. Si actualizas el backend, debes hacer un `pull` o subir los nuevos archivos de la carpeta `backend/` a tu consola de PythonAnywhere y recargar el servidor desde la pestaña Web.

¡Desarrollado con ❤️ para mejorar la gestión clínica!