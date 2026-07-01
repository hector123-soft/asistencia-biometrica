import base64
import numpy as np
import cv2
from deepface import DeepFace

# Umbral de distancia: si la distancia entre dos encodings es menor a
# este valor, se consideran el mismo rostro. DeepFace con el modelo
# por defecto (VGG-Face) suele funcionar bien alrededor de 0.4.
UMBRAL_COINCIDENCIA = 0.4


def _decodificar_imagen(imagen_base64):
    """
    Convierte una imagen en formato base64 (como la envía el navegador)
    a un formato que OpenCV/DeepFace puedan procesar.
    """
    # La imagen viene como "data:image/jpeg;base64,XXXXX" -> nos quedamos
    # solo con la parte después de la coma
    encabezado, datos = imagen_base64.split(",", 1)
    bytes_imagen = base64.b64decode(datos)
    arreglo = np.frombuffer(bytes_imagen, dtype=np.uint8)
    imagen = cv2.imdecode(arreglo, cv2.IMREAD_COLOR)
    return imagen


def generar_encoding(imagen_base64):
    """
    Recibe una foto en base64, detecta el rostro y devuelve su encoding
    (una lista de números que representa el rostro).
    Devuelve None si no se detectó ningún rostro.
    """
    imagen = _decodificar_imagen(imagen_base64)

    try:
        resultado = DeepFace.represent(
            img_path=imagen,
            model_name="VGG-Face",
            enforce_detection=True  # falla si no encuentra un rostro
        )
        # DeepFace devuelve una lista (por si hay varios rostros);
        # tomamos el primero.
        encoding = resultado[0]["embedding"]
        return encoding
    except ValueError:
        # Esto ocurre cuando DeepFace no logra detectar ningún rostro
        # en la imagen (mala luz, ángulo, etc.)
        return None


def comparar_encoding(encoding_nuevo, personas_guardadas):
    """
    Compara un encoding nuevo contra la lista de personas guardadas
    usando distancia coseno (la métrica recomendada para VGG-Face).
    Devuelve la persona más parecida si está dentro del umbral,
    o None si no hay ninguna coincidencia suficientemente cercana.
    """
    encoding_nuevo = np.array(encoding_nuevo)

    mejor_persona = None
    menor_distancia = None

    for persona in personas_guardadas:
        encoding_guardado = np.array(persona["encoding"])

        # Distancia coseno = 1 - similitud coseno entre los dos vectores
        similitud = np.dot(encoding_nuevo, encoding_guardado) / (
            np.linalg.norm(encoding_nuevo) * np.linalg.norm(encoding_guardado)
        )
        distancia = 1 - similitud

        if menor_distancia is None or distancia < menor_distancia:
            menor_distancia = distancia
            mejor_persona = persona

    if mejor_persona is not None and menor_distancia < UMBRAL_COINCIDENCIA:
        return mejor_persona

    return None
