# TC-015 — Fronteras del bloqueo y de la inactividad [accion=falla 5 veces seguidas y luego usa la contraseña correcta]

| Campo | Valor |
|---|---|
| Historia | HU-002 |
| Riesgo | R-06 (P2) |
| Técnica | BVA |
| Tipo de ejecución | API |
| Fecha de ejecución | 19/12/2026 14:50:55 |
| Duración | 0.19 s |
| **Estado** | **PASSED** |

## Diseño del caso

- **Precondición:** la clienta "rosa.diaz@correo.test"
- **Pasos:** falla 5 veces seguidas y luego usa la contraseña correcta
- **Resultado esperado:** responde 423 CUENTA_BLOQUEADA

## Resultado obtenido

| # | Verificación | Resultado | Obtenido |
|---|---|---|---|
| 1 | Tras 5 fallos, la contraseña correcta responde 423 CUENTA_BLOQUEADA | ✅ Cumple | 423 CUENTA_BLOQUEADA |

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
