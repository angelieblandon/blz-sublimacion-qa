# TC-004 — Fronteras de la contraseña y del celular [contrasena=abcdefgh, celular=987654321]

| Campo | Valor |
|---|---|
| Historia | HU-001 |
| Riesgo | R-06 (P2) |
| Técnica | BVA |
| Tipo de ejecución | API |
| Fecha de ejecución | 19/12/2026 14:50:54 |
| Duración | 0.11 s |
| **Estado** | **PASSED** |

## Diseño del caso

- **Precondición:** un visitante sin cuenta
- **Pasos:** se registra con contraseña "abcdefgh" y celular "987654321"
- **Resultado esperado:** el sistema responde 422 CONTRASENA_INVALIDA (sin número)

## Resultado obtenido

| # | Verificación | Resultado | Obtenido |
|---|---|---|---|
| 1 | Responde 422 CONTRASENA_INVALIDA | ✅ Cumple | 422 CONTRASENA_INVALIDA |

**Notas:** Contraseña de 8 caracteres; celular de 9 dígitos

## Registro de ejecución


**1. Visitante → `POST /api/registro` → 422**


Petición:
```json
{
 "nombres": "Rosa",
 "apellidos": "Díaz Quispe",
 "correo": "tc-004@correo.test",
 "celular": "987654321",
 "contrasena": "***",
 "consentimiento": true
}
```
Respuesta:
```json
{
 "codigo": "CONTRASENA_INVALIDA",
 "mensaje": "La contraseña debe tener de 8 a 64 caracteres, con al menos una letra y un número.",
 "campo": "contrasena"
}
```
