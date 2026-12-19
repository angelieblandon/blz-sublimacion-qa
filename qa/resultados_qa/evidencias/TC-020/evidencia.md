# TC-020 — Mismo mensaje para correo inexistente y contraseña errónea

| Campo | Valor |
|---|---|
| Historia | HU-002 |
| Riesgo | R-06 (P2) |
| Técnica | SEC |
| Tipo de ejecución | API |
| Fecha de ejecución | 19/12/2026 14:50:56 |
| Duración | 0.13 s |
| **Estado** | **PASSED** |

## Diseño del caso

- **Precondición:** —
- **Pasos:** se intenta iniciar sesión con "noexiste@correo.test" y luego con "rosa.diaz@correo.test" y una contraseña errónea
- **Resultado esperado:** ambos intentos responden 401 CREDENCIALES_INVALIDAS con el mensaje "Correo o contraseña incorrectos"

## Resultado obtenido

| # | Verificación | Resultado | Obtenido |
|---|---|---|---|
| 1 | Ambos responden 401 CREDENCIALES_INVALIDAS | ✅ Cumple | 401/401 |
| 2 | El mensaje es idéntico: "Correo o contraseña incorrectos" | ✅ Cumple | Correo o contraseña incorrectos |

## Registro de ejecución


**1. Visitante → `POST /api/login` → 401**


Petición:
```json
{
 "correo": "noexiste@correo.test",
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

**2. Visitante → `POST /api/login` → 401**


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
