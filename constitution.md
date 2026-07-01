# Constitución del proyecto

Reglas no negociables que aplican a todo el desarrollo de este proyecto,
sin importar qué feature se esté construyendo.

## 1. Privacidad de datos biométricos
- Los datos biométricos (encodings faciales) NUNCA se envían a servicios
  externos ni a la nube. Todo se procesa y almacena en el servidor local.
- El archivo de base de datos (`*.db`) nunca se sube al repositorio Git.
- Antes de registrar el rostro de una persona, debe mostrarse una pantalla
  de consentimiento explícito.

## 2. Arquitectura
- El backend siempre se implementa en Python (Flask o FastAPI).
- El backend se expone por HTTP sobre la red local (LAN), demostrando
  conectividad TCP/IP real entre dispositivos.
- El frontend es HTML/JS puro, sin necesidad de instalación en el
  dispositivo cliente. Debe funcionar en navegador de PC y de celular.

## 3. Simplicidad
- Se usan librerías ya existentes y probadas para reconocimiento facial
  (`DeepFace` o `face_recognition`). No se implementan algoritmos de
  reconocimiento desde cero.
- Se prioriza SQLite como base de datos por su simplicidad, salvo que
  el alcance del proyecto crezca y lo justifique.

## 4. Documentación
- Todo el código debe quedar documentado en el `README.md`, incluyendo
  instrucciones de instalación y ejecución, para que cualquier PC con
  Python pueda correr el proyecto.
- Cada feature nueva debe tener su propio `spec.md`, `plan.md` y
  `tasks.md` dentro de `specs/`.
