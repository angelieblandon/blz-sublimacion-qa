# TC-025 — Correo inexistente, enlace reutilizado y enlace anterior

| Campo | Valor |
|---|---|
| Historia | HU-003 |
| Riesgo | R-06 (P2) |
| Técnica | EG |
| Tipo de ejecución | API |
| Fecha de ejecución | 19/12/2026 14:50:57 |
| Duración | 0.15 s |
| **Estado** | **PASSED** |

## Diseño del caso

- **Precondición:** —
- **Pasos:** 1) se pide recuperar "noexiste@correo.test" 2) se usa por segunda vez un enlace ya utilizado 3) se piden dos enlaces seguidos y se usa el primero
- **Resultado esperado:** 1) responde 200 con el mismo mensaje y no se envía ningún correo 2) responde 410 ENLACE_VENCIDO 3) responde 410 ENLACE_VENCIDO

## Resultado obtenido

| # | Verificación | Resultado | Obtenido |
|---|---|---|---|
| 1 | 1) Correo inexistente: 200 con el mismo mensaje | ✅ Cumple | Si el correo está registrado, te enviamos un enlace. Revisa tu bandeja |
| 2 | 1) No se envía ningún correo a la dirección inexistente | ✅ Cumple | 0 |
| 3 | 2) Enlace ya usado: 410 ENLACE_VENCIDO | ✅ Cumple | 410 |
| 4 | 3) Primer enlace tras pedir otro: 410 ENLACE_VENCIDO | ✅ Cumple | 410 |

## Registro de ejecución


**1. Visitante → `POST /api/recuperar` → 200**


Petición:
```json
{
 "correo": "noexiste@correo.test"
}
```
Respuesta:
```json
{
 "mensaje": "Si el correo está registrado, te enviamos un enlace. Revisa tu bandeja"
}
```

**2. Visitante → `POST /api/recuperar` → 200**


Petición:
```json
{
 "correo": "rosa.diaz@correo.test"
}
```
Respuesta:
```json
{
 "mensaje": "Si el correo está registrado, te enviamos un enlace. Revisa tu bandeja"
}
```

**3. Visitante → `POST /api/restablecer` → 200**


Petición:
```json
{
 "token": "***",
 "contrasena": "***"
}
```
Respuesta:
```json
{
 "mensaje": "Tu contraseña se actualizó. Ya puedes iniciar sesión."
}
```

**4. Visitante → `POST /api/restablecer` → 410**


Petición:
```json
{
 "token": "***",
 "contrasena": "***"
}
```
Respuesta:
```json
{
 "codigo": "ENLACE_VENCIDO",
 "mensaje": "El enlace venció o ya fue usado. Pide uno nuevo."
}
```

**5. Visitante → `POST /api/recuperar` → 200**


Petición:
```json
{
 "correo": "rosa.diaz@correo.test"
}
```
Respuesta:
```json
{
 "mensaje": "Si el correo está registrado, te enviamos un enlace. Revisa tu bandeja"
}
```
- 🔧 *Preparación:* Reloj del entorno: 19/12/2026 09:01:00 (hora de Lima)

**6. Visitante → `POST /api/recuperar` → 200**


Petición:
```json
{
 "correo": "rosa.diaz@correo.test"
}
```
Respuesta:
```json
{
 "mensaje": "Si el correo está registrado, te enviamos un enlace. Revisa tu bandeja"
}
```

**7. Visitante → `POST /api/restablecer` → 410**


Petición:
```json
{
 "token": "***",
 "contrasena": "***"
}
```
Respuesta:
```json
{
 "codigo": "ENLACE_VENCIDO",
 "mensaje": "El enlace venció o ya fue usado. Pide uno nuevo."
}
```
