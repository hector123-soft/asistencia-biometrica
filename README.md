# Sistema de asistencia biométrica en red local (TCP/IP)

Proyecto académico de redes. Registra la asistencia por reconocimiento facial
desde una PC que actúa como servidor. Cualquier celular o PC con navegador
conectado a la misma red puede usarlo, sin instalar nada.

## Qué hace
- Registra el rostro de una persona con la cámara del navegador.
- Marca la asistencia comparando el rostro con los ya registrados.
- Se comunica por HTTPS dentro de la red local.

## Cómo funciona
```
Navegador (PC o celular)
        |  HTTPS por la red local, puerto 5000
        v
Servidor Flask (app.py)
        |-- face_service.py : reconocimiento facial (DeepFace, VGG-Face)
        |-- database.py     : SQLite (personas y asistencias)
```

## Instalación
```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# Linux:   source .venv/bin/activate
pip install -r requirements.txt
python app.py
```

El primer arranque crea `cert.pem` y `key.pem`. Luego abre desde otro
dispositivo de la misma red:

| Página | Dirección |
|---|---|
| Registrar rostro | `https://<IP-del-servidor>:5000/camara` |
| Marcar asistencia | `https://<IP-del-servidor>:5000/asistencia` |

El navegador mostrará un aviso porque el certificado es autofirmado.

## Seguridad y privacidad
- Los datos biométricos se guardan solo en el equipo local.
- La base de datos, los certificados y las claves privadas no se suben al
  repositorio (ver `.gitignore`).
- El modo debug está apagado por defecto.

## Pendiente
- Página de historial de asistencias.
- Pantalla de consentimiento antes de registrar un rostro.
- Inicio de sesión para restringir quién puede registrar personas.

## Documentación
La especificación, el plan y las tareas están en `specs/001-registro-asistencia/`.
