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
    cursor.execute("INSERT IGNORE INTO Roles (nombre_rol) VALUES ('Administrador'), ('Operador')")
    cursor.execute("SELECT id_rol FROM Roles WHERE nombre_rol = 'Administrador'")
    id_rol = cursor.fetchone()[0]
    hash_ = generate_password_hash(PASSWORD)

    cursor.execute("SELECT id_user FROM Usuarios WHERE username = %s", (USERNAME,))
    if cursor.fetchone():
        cursor.execute(
            "UPDATE Usuarios SET password=%s, id_rol=%s, estado=1 WHERE username=%s",
            (hash_, id_rol, USERNAME),
        )
        print("Contraseña restablecida para:", USERNAME)
    else:
        cursor.execute(
            "INSERT INTO Usuarios (nombre, username, password, id_rol, estado) VALUES (%s,%s,%s,%s,1)",
            ("Administrador del sistema", USERNAME, hash_, id_rol),
        )
        print("Admin creado:", USERNAME)
    conexion.commit()
finally:
    cursor.close()
    conexion.close()