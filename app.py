import os

from flask import Flask, render_template, request, jsonify
from database import inicializar_db, guardar_persona, obtener_personas, guardar_asistencia
from face_service import generar_encoding, comparar_encoding
from generar_certificado import generar_certificado

app = Flask(__name__)


@app.route("/")
def inicio():
    return "Servidor de asistencia biométrico funcionando correctamente."


@app.route("/camara")
def camara():
    """Muestra la página con acceso a la cámara para registrar un rostro."""
    return render_template("camara.html")


@app.route("/asistencia")
def asistencia():
    """Muestra la página para marcar asistencia con la cámara."""
    return render_template("asistencia.html")


@app.route("/api/registrar", methods=["POST"])
def registrar():
    """
    Recibe un nombre y una foto, genera el encoding facial con DeepFace,
    y guarda a la persona en la base de datos.
    """
    datos = request.get_json()
    nombre = datos.get("nombre")
    imagen_base64 = datos.get("imagen")

    if not nombre or not imagen_base64:
        return jsonify({"mensaje": "Falta el nombre o la imagen."}), 400

    encoding = generar_encoding(imagen_base64)

    if encoding is None:
        return jsonify({
            "mensaje": "No se detectó ningún rostro en la foto. Intenta con mejor luz."
        }), 400

    persona_id = guardar_persona(nombre, encoding)

    return jsonify({
        "mensaje": f"Rostro de '{nombre}' registrado correctamente (ID {persona_id})."
    })


@app.route("/api/verificar", methods=["POST"])
def verificar():
    """
    Recibe una foto, genera su encoding, lo compara contra las personas
    ya registradas. Si coincide, guarda una asistencia. Si no, informa
    que el rostro no fue reconocido.
    """
    datos = request.get_json()
    imagen_base64 = datos.get("imagen")

    if not imagen_base64:
        return jsonify({"mensaje": "No se recibió ninguna imagen."}), 400

    encoding_nuevo = generar_encoding(imagen_base64)

    if encoding_nuevo is None:
        return jsonify({
            "mensaje": "No se detectó ningún rostro en la foto. Intenta con mejor luz."
        }), 400

    personas = obtener_personas()

    if not personas:
        return jsonify({
            "mensaje": "Aún no hay ninguna persona registrada en el sistema."
        }), 400

    persona_encontrada = comparar_encoding(encoding_nuevo, personas)

    if persona_encontrada is None:
        return jsonify({"mensaje": "Rostro no reconocido. No se marcó asistencia."})

    guardar_asistencia(persona_encontrada["id"])

    return jsonify({
        "mensaje": f"Asistencia registrada para '{persona_encontrada['nombre']}'."
    })


if __name__ == "__main__":
    inicializar_db()
    generar_certificado()  # crea cert.pem y key.pem solo si no existen
    app.run(
        host="0.0.0.0",
        port=5000,
        # Nunca activar debug en una red compartida: permite ejecutar código.
        debug=os.environ.get("FLASK_DEBUG") == "1",
        ssl_context=("cert.pem", "key.pem")
    )
