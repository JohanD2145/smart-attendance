"""
Smart Attendance QR - Sistema Anti-Fraude de Asistencia
Ejecutar: python app.py
Acceder:  http://localhost:5000
"""

from flask import Flask
from controllers.routes import register_routes

app = Flask(__name__)
app.secret_key = "smart_attendance_secret_2024"

register_routes(app)

if __name__ == "__main__":
    print("=" * 50)
    print("  Smart Attendance QR - Sistema Anti-Fraude")
    print("  Accede en: http://localhost:5000")
    print("=" * 50)
    app.run(host="0.0.0.0", debug=True, port=5000)
