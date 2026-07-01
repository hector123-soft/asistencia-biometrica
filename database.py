import sqlite3
import json
from datetime import datetime

DB_NAME = "asistencia.db"


def obtener_conexion():
    """Abre una conexión a la base de datos SQLite."""
    conexion = sqlite3.connect(DB_NAME)
    conexion.row_factory = sqlite3.Row  # permite acceder a columnas por nombre
    return conexion


def inicializar_db():
    """Crea las tablas si no existen. Se debe llamar al arrancar la app."""
    conexion = obtener_conexion()
    cursor = conexion.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS personas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            encoding_facial TEXT NOT NULL,
            fecha_registro TEXT NOT NULL
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS asistencias (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            persona_id INTEGER NOT NULL,
            fecha_hora TEXT NOT NULL,
            FOREIGN KEY (persona_id) REFERENCES personas (id)
        )
    """)

    conexion.commit()
    conexion.close()


def guardar_persona(nombre, encoding):
    """
    Guarda una persona nueva.
    'encoding' es una lista de números (vector facial) que se convierte
    a JSON para poder guardarlo como texto en SQLite.
    """
    conexion = obtener_conexion()
    cursor = conexion.cursor()

    encoding_json = json.dumps(encoding)
    fecha_registro = datetime.now().isoformat()

    cursor.execute(
        "INSERT INTO personas (nombre, encoding_facial, fecha_registro) VALUES (?, ?, ?)",
        (nombre, encoding_json, fecha_registro)
    )

    conexion.commit()
    persona_id = cursor.lastrowid
    conexion.close()
    return persona_id


def obtener_personas():
    """
    Devuelve todas las personas registradas, con su encoding ya
    convertido de vuelta a lista de números (no como texto JSON).
    """
    conexion = obtener_conexion()
    cursor = conexion.cursor()
    cursor.execute("SELECT id, nombre, encoding_facial FROM personas")
    filas = cursor.fetchall()
    conexion.close()

    personas = []
    for fila in filas:
        personas.append({
            "id": fila["id"],
            "nombre": fila["nombre"],
            "encoding": json.loads(fila["encoding_facial"])
        })
    return personas


def guardar_asistencia(persona_id):
    """Registra una asistencia con la fecha/hora actual."""
    conexion = obtener_conexion()
    cursor = conexion.cursor()

    fecha_hora = datetime.now().isoformat()
    cursor.execute(
        "INSERT INTO asistencias (persona_id, fecha_hora) VALUES (?, ?)",
        (persona_id, fecha_hora)
    )

    conexion.commit()
    conexion.close()


def obtener_historial():
    """
    Devuelve el historial de asistencias, incluyendo el nombre de la
    persona (join entre las dos tablas).
    """
    conexion = obtener_conexion()
    cursor = conexion.cursor()
    cursor.execute("""
        SELECT asistencias.id, personas.nombre, asistencias.fecha_hora
        FROM asistencias
        JOIN personas ON asistencias.persona_id = personas.id
        ORDER BY asistencias.fecha_hora DESC
    """)
    filas = cursor.fetchall()
    conexion.close()

    return [
        {"id": fila["id"], "nombre": fila["nombre"], "fecha_hora": fila["fecha_hora"]}
        for fila in filas
    ]
