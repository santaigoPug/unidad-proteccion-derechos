import os
from werkzeug.security import generate_password_hash
from app.db import get_db_connection

USERNAME = os.getenv("ADMIN_USER", "admin")
PASSWORD = os.getenv("ADMIN_PASSWORD")

if not PASSWORD or len(PASSWORD) < 8:
    raise SystemExit("Define ADMIN_PASSWORD (mínimo 8 caracteres).")

conexion = get_db_connection()
cursor = conexion.cursor()
try:
    cursor.execute("INSERT IGNORE INTO roles (nombre_rol) VALUES ('Administrador'), ('Operador')")
    cursor.execute("SELECT id_rol FROM roles WHERE nombre_rol = 'Administrador'")
    id_rol = cursor.fetchone()[0]
    cursor.execute(
        "INSERT INTO usuarios (nombre, username, password, id_rol, estado) VALUES (%s,%s,%s,%s,1)",
        ("Administrador del sistema", USERNAME, generate_password_hash(PASSWORD), id_rol),
    )
    conexion.commit()
    print("Admin creado:", USERNAME)
finally:
    cursor.close()
    conexion.close()