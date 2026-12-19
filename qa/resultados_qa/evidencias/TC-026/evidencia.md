# TC-026 — Cuenta bloqueada que recupera su contraseña

| Campo | Valor |
|---|---|
| Historia | HU-003 |
| Riesgo | R-06 (P2) |
| Técnica | TE |
| Tipo de ejecución | API |
| Fecha de ejecución | 19/12/2026 14:50:57 |
| Duración | 0.24 s |
| **Estado** | **PASSED** |

## Diseño del caso

- **Precondición:** la clienta está bloqueada por 5 intentos fallidos
- **Pasos:** define una contraseña nueva con el enlace
- **Resultado esperado:** su cuenta queda desbloqueada y puede iniciar sesión de inmediato

## Resultado obtenido

| # | Verificación | Resultado | Obtenido |
|---|---|---|---|
| 1 | Precondición: la cuenta está bloqueada (423) | ✅ Cumple | 423 |
| 2 | Tras definir la contraseña nueva, inicia sesión de inmediato (200) | ✅ Cumple | 200 |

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

**5. Rosa (clienta) → `POST /api/login` → 401**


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

**6. Rosa (clienta) → `POST /api/login` → 423**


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
 "codigo": "CUENTA_BLOQUEADA",
 "mensaje": "Tu cuenta está bloqueada por 15 minutos. Puedes recuperar tu contraseña para entrar ahora."
}
```

**7. Rosa (clienta) → `POST /api/recuperar` → 200**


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

**8. Rosa (clienta) → `POST /api/restablecer` → 200**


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

**9. Rosa (clienta) → `POST /api/login` → 200**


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
