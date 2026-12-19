# TC-014 — Fronteras del bloqueo y de la inactividad [accion=falla 4 veces seguidas y luego usa la contraseña correcta]

| Campo | Valor |
|---|---|
| Historia | HU-002 |
| Riesgo | R-06 (P2) |
| Técnica | BVA |
| Tipo de ejecución | API |
| Fecha de ejecución | 19/12/2026 14:50:55 |
| Duración | 0.28 s |
| **Estado** | **PASSED** |

## Diseño del caso

- **Precondición:** la clienta "rosa.diaz@correo.test"
- **Pasos:** falla 4 veces seguidas y luego usa la contraseña correcta
- **Resultado esperado:** responde 200 y el conteo vuelve a 0

## Resultado obtenido

| # | Verificación | Resultado | Obtenido |
|---|---|---|---|
| 1 | Tras 4 fallos, la contraseña correcta responde 200 | ✅ Cumple | 200 |
| 2 | El conteo volvió a 0: otros 4 fallos no bloquean (200) | ✅ Cumple | 200 |

## Registro de ejecución


**1. Rosa (clienta) → `POST /api/login` → 401**


Petición:
```json
{
 "correo": "rosa.diaz@correo.test",
 "contrasena": "***"
}
```
Respuesta:
```json
{
 "codigo": "CREDENCIALES_INVALIDAS",
 "mensaje": "Correo o contraseña incorrectos"
}
```

**2. Rosa (clienta) → `POST /api/login` → 401**


Petición:
```json
{
 "correo": "rosa.diaz@correo.test",
 "contrasena": "***"
}
```
Respuesta:
```json
{
 "codigo": "CREDENCIALES_INVALIDAS",
 "mensaje": "Correo o contraseña incorrectos"
}
```

**3. Rosa (clienta) → `POST /api/login` → 401**


Petición:
```json
{
 "correo": "rosa.diaz@correo.test",
 "contrasena": "***"
}
```
Respuesta:
```json
{
 "codigo": "CREDENCIALES_INVALIDAS",
 "mensaje": "Correo o contraseña incorrectos"
}
```

**4. Rosa (clienta) → `POST /api/login` → 401**


Petición:
```json
{
 "correo": "rosa.diaz@correo.test",
 "contrasena": "***"
}
```
Respuesta:
```json
{
 "codigo": "CREDENCIALES_INVALIDAS",
 "mensaje": "Correo o contraseña incorrectos"
}
```

**5. Rosa (clienta) → `POST /api/login` → 200**


Petición:
```json
{
 "correo": "rosa.diaz@correo.test",
 "contrasena": "***"
}
```
Respuesta:
```json
{
 "usuario": {
  "id": 1,
  "nombres": "Rosa",
  "apellidos": "Díaz Quispe",
  "correo": "rosa.diaz@correo.test",
  "rol": "cliente"
 },
 "csrf": "***"
}
```
Cookie de sesión emitida (valor oculto); atributos: HttpOnly, Secure, SameSite=lax

**6. Rosa (clienta) → `POST /api/login` → 401**


Petición:
```json
{
 "correo": "rosa.diaz@correo.test",
 "contrasena": "***"
}
```
Respuesta:
```json
{
 "codigo": "CREDENCIALES_INVALIDAS",
 "mensaje": "Correo o contraseña incorrectos"
}
```

**7. Rosa (clienta) → `POST /api/login` → 401**


Petición:
```json
{
 "correo": "rosa.diaz@correo.test",
 "contrasena": "***"
}
```
Respuesta:
```json
{
 "codigo": "CREDENCIALES_INVALIDAS",
 "mensaje": "Correo o contraseña incorrectos"
}
```

**8. Rosa (clienta) → `POST /api/login` → 401**


Petición:
```json
{
 "correo": "rosa.diaz@correo.test",
 "contrasena": "***"
}
```
Respuesta:
```json
{
 "codigo": "CREDENCIALES_INVALIDAS",
 "mensaje": "Correo o contraseña incorrectos"
}
```

**9. Rosa (clienta) → `POST /api/login` → 401**


Petición:
```json
{
 "correo": "rosa.diaz@correo.test",
 "contrasena": "***"
}
```
Respuesta:
```json
{
 "codigo": "CREDENCIALES_INVALIDAS",
 "mensaje": "Correo o contraseña incorrectos"
}
```

**10. Rosa (clienta) → `POST /api/login` → 200**


Petición:
```json
{
 "correo": "rosa.diaz@correo.test",
 "contrasena": "***"
}
```
Respuesta:
```json
{
 "usuario": {
  "id": 1,
  "nombres": "Rosa",
  "apellidos": "Díaz Quispe",
  "correo": "rosa.diaz@correo.test",
  "rol": "cliente"
 },
 "csrf": "***"
}
```
Cookie de sesión emitida (valor oculto); atributos: HttpOnly, Secure, SameSite=lax
