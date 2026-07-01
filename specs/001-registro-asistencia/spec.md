# Especificación: Registro de asistencia biométrico

## Objetivo
Permitir que una persona registre su rostro una vez, y luego marque
asistencia mostrando su rostro a una cámara, quedando el registro con
fecha y hora, accesible desde cualquier dispositivo con navegador
conectado a la misma red local.

## Resultado esperado
Un sistema web que, corriendo en un solo servidor dentro de una red
local (LAN), permite:
1. Registrar nuevas personas con su rostro.
2. Verificar un rostro contra los ya registrados.
3. Guardar y consultar el historial de asistencias.

## Criterios de aceptación (verificables)
- [ ] Un dispositivo cliente (PC o celular) puede acceder a la app
      desde el navegador usando la IP local del servidor, sin instalar
      nada.
- [ ] Al registrar un rostro nuevo con un nombre, el sistema lo guarda
      y puede reconocerlo en un intento posterior.
- [ ] Al mostrar un rostro ya registrado, el sistema identifica a la
      persona correcta y guarda un registro de asistencia con fecha y
      hora.
- [ ] Al mostrar un rostro NO registrado, el sistema indica que no lo
      reconoce (no marca asistencia falsa).
- [ ] Existe una vista donde se puede consultar el historial de
      asistencias registradas.
- [ ] El servidor es alcanzable desde al menos un segundo dispositivo
      distinto al que lo aloja, dentro de la misma red.

## Modelo de datos

**Tabla `personas`**
| Campo | Tipo | Descripción |
|---|---|---|
| id | entero, PK | identificador único |
| nombre | texto | nombre de la persona |
| encoding_facial | blob/texto | vector generado por la librería de reconocimiento |
| fecha_registro | fecha/hora | cuándo se registró |

**Tabla `asistencias`**
| Campo | Tipo | Descripción |
|---|---|---|
| id | entero, PK | identificador único |
| persona_id | entero, FK -> personas.id | quién marcó asistencia |
| fecha_hora | fecha/hora | momento exacto del registro |

## Restricciones técnicas
- Backend: Python (Flask o FastAPI).
- Reconocimiento facial: `DeepFace` (o `face_recognition` como alternativa).
- Base de datos: SQLite.
- Frontend: HTML + JavaScript, acceso a cámara vía `getUserMedia`.
- Debe funcionar dentro de una red local (LAN), sin depender de
  servicios en la nube.

## Fuera de alcance (por ahora)
- Autenticación de usuarios administradores.
- Reportes avanzados o exportación a Excel/PDF.
- Reconocimiento en tiempo real por video continuo (se captura una
  foto por intento, no streaming continuo).
