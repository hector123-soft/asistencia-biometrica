# Sistema de asistencia biométrico (TCP/IP)

Proyecto académico de redes: sistema de control de asistencia mediante
reconocimiento facial, servido desde una PC en la red local y accesible
desde cualquier dispositivo con navegador conectado a la misma red.

## Estado del proyecto
Actualmente en fase de especificación (SDD). Ver:
- `constitution.md` — reglas fijas del proyecto
- `specs/001-registro-asistencia/spec.md` — qué se va a construir
- `specs/001-registro-asistencia/plan.md` — arquitectura y stack técnico
- `specs/001-registro-asistencia/tasks.md` — tareas en orden de implementación

## Cómo se va a ejecutar (una vez implementado)
```bash
pip install -r requirements.txt
python app.py
```
Luego, desde cualquier dispositivo en la misma red, abrir en el
navegador: `http://<IP-del-servidor>:5000`

## Nota sobre privacidad
Los datos biométricos se almacenan únicamente en local. El archivo de
base de datos no se sube a este repositorio (ver `.gitignore`).
