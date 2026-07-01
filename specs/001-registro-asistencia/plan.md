# Plan técnico: Registro de asistencia biométrico

## Arquitectura

```
Cliente (navegador, PC o celular)
        |  HTTP sobre LAN (TCP/IP)
        v
Servidor Flask (Python)
        |
        +--> Módulo de reconocimiento facial (DeepFace)
        |
        +--> Base de datos SQLite (personas, asistencias)
```

## Stack técnico
| Capa | Tecnología |
|---|---|
| Backend / API | Flask |
| Reconocimiento facial | DeepFace |
| Base de datos | SQLite (vía `sqlite3` de la librería estándar) |
| Frontend | HTML + JavaScript (`getUserMedia`) + CSS simple |
| Comunicación | HTTP/REST sobre la red LAN |

## Componentes y responsabilidades
1. **`app.py`** — servidor Flask, define las rutas (endpoints) y arranca
   el servidor escuchando en `0.0.0.0` (para ser visible en la red, no
   solo en localhost).
2. **`database.py`** — funciones para crear las tablas, guardar personas,
   guardar asistencias, y consultar historial.
3. **`face_service.py`** — funciones que envuelven DeepFace: generar
   encoding de una imagen, comparar encoding contra los guardados.
4. **`static/` y `templates/`** — frontend: página de registro, página
   de marcar asistencia, y página de historial.

## Endpoints previstos
| Método | Ruta | Función |
|---|---|---|
| GET | `/` | página principal |
| GET | `/registro` | formulario para registrar una persona nueva |
| POST | `/api/registrar` | recibe nombre + imagen, guarda encoding |
| GET | `/asistencia` | pantalla para marcar asistencia con cámara |
| POST | `/api/verificar` | recibe imagen, compara y registra asistencia si coincide |
| GET | `/historial` | lista de asistencias registradas |

## Riesgos y mitigación
| Riesgo | Mitigación |
|---|---|
| Instalación de librerías de reconocimiento facial puede fallar en Windows | Usar `DeepFace`, que no depende de compilar `dlib` manualmente |
| `getUserMedia` requiere HTTPS fuera de `localhost` | Probar acceso por IP local primero; si el navegador bloquea la cámara, generar certificado autofirmado o usar Chrome con flag de excepción para IPs locales de prueba |
| Todos los dispositivos deben estar en la misma red | Confirmar antes de la demo que el servidor y los clientes están en la misma LAN/Wi-Fi |
| Precisión del reconocimiento baja por mala luz | Probar con buena iluminación antes de la sustentación |

## Dependencias (requirements.txt previsto)
```
flask
deepface
opencv-python
```
