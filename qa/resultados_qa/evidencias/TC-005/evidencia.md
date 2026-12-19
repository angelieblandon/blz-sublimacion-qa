# TC-005 — Fronteras de la contraseña y del celular [contrasena=B1aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa, celular=987654321]

| Campo | Valor |
|---|---|
| Historia | HU-001 |
| Riesgo | R-06 (P2) |
| Técnica | BVA |
| Tipo de ejecución | API |
| Fecha de ejecución | 19/12/2026 14:50:54 |
| Duración | 0.14 s |
| **Estado** | **PASSED** |

## Diseño del caso

- **Precondición:** un visitante sin cuenta
- **Pasos:** se registra con contraseña "B1aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa" y celular "987654321"
- **Resultado esperado:** el sistema responde 201 (64 caracteres)

## Resultado obtenido

| # | Verificación | Resultado | Obtenido |
|---|---|---|---|
| 1 | Responde 201 | ✅ Cumple | 201  |

**Notas:** Contraseña de 64 caracteres; celular de 9 dígitos

## Registro de ejecución


**1. Visitante → `POST /api/registro` → 201**


Petición:
```json
{
 "nombres": "Rosa",
 "apellidos": "Díaz Quispe",
 "correo": "tc-005@correo.test",
 "celular": "987654321",
 "contrasena": "***",
 "consentimiento": true
}
```
Respuesta:
```json
{
 "usuario": {
  "id": 4,
  "nombres": "Rosa",
  "apellidos": "Díaz Quispe",
  "correo": "tc-005@correo.test",
  "rol": "cliente"
 },
 "csrf": "***"
}
```
Cookie de sesión emitida (valor oculto); atributos: HttpOnly, Secure, SameSite=lax
