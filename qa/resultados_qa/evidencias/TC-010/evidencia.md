# TC-010 — Correo ya registrado, con otras mayúsculas

| Campo | Valor |
|---|---|
| Historia | HU-001 |
| Riesgo | R-06 (P2) |
| Técnica | EG |
| Tipo de ejecución | API |
| Fecha de ejecución | 19/12/2026 14:50:54 |
| Duración | 0.14 s |
| **Estado** | **PASSED** |

## Diseño del caso

- **Precondición:** existe la cuenta "rosa.diaz@correo.test"
- **Pasos:** un visitante se registra con el correo "Rosa.Diaz@Correo.test"
- **Resultado esperado:** el sistema responde 409 CORREO_REGISTRADO; no se crea otra cuenta

## Resultado obtenido

| # | Verificación | Resultado | Obtenido |
|---|---|---|---|
| 1 | Responde 409 CORREO_REGISTRADO | ✅ Cumple | 409 CORREO_REGISTRADO |
| 2 | No se creó otra cuenta: la contraseña del intento no sirve (401) | ✅ Cumple | 401 |

## Registro de ejecución


**1. Visitante → `POST /api/registro` → 409**


Petición:
```json
{
 "nombres": "Rosa",
 "apellidos": "Díaz Quispe",
 "correo": "Rosa.Diaz@Correo.test",
 "celular": "987654321",
 "contrasena": "***",
 "consentimiento": true
}
```
Respuesta:
```json
{
 "codigo": "CORREO_REGISTRADO",
 "mensaje": "Ese correo ya tiene una cuenta. Inicia sesión o recupera tu contraseña.",
 "campo": "correo"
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
