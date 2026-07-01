# Tareas: Registro de asistencia biométrico

Orden recomendado. Cada tarea se hace y se prueba antes de pasar a la
siguiente.

- [ ] **T1. Servidor base**
  Crear `app.py` con Flask, una ruta `/` de prueba, y arrancarlo con
  `host="0.0.0.0"`. Confirmar que se puede acceder desde otro
  dispositivo en la misma red usando la IP local del servidor.

- [ ] **T2. Base de datos**
  Crear `database.py`, generar las tablas `personas` y `asistencias`
  en SQLite según el modelo de datos del `spec.md`.

- [ ] **T3. Frontend de cámara**
  Crear una página HTML simple con acceso a la cámara vía
  `getUserMedia`, que capture una foto y la envíe al backend (aún sin
  procesar nada del lado del servidor).

- [ ] **T4. Registro de personas**
  Crear `face_service.py` con la función de generar encoding usando
  DeepFace. Implementar el endpoint `/api/registrar`: recibe nombre +
  imagen, genera encoding, lo guarda en la base de datos.

- [ ] **T5. Verificación de asistencia**
  Implementar el endpoint `/api/verificar`: recibe una imagen, genera
  su encoding, lo compara contra los guardados, y si coincide, guarda
  un registro en `asistencias`.

- [ ] **T6. Pantalla de historial**
  Crear la vista `/historial` que muestra la lista de asistencias
  registradas (nombre + fecha/hora).

- [ ] **T7. Prueba de red real**
  Probar el flujo completo desde un segundo dispositivo (celular)
  conectado a la misma red, para confirmar la conectividad TCP/IP de
  extremo a extremo.

- [ ] **T8. Documentación final**
  Completar el `README.md` con instrucciones de instalación, ejecución
  y justificación técnica, para la sustentación.
