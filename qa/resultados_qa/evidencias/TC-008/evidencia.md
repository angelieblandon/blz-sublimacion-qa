# TC-008 — Fronteras de la contraseña y del celular [contrasena=Blz2026clave, celular=9876543210]

| Campo | Valor |
|---|---|
| Historia | HU-001 |
| Riesgo | R-06 (P2) |
| Técnica | BVA |
| Tipo de ejecución | API |
| Fecha de ejecución | 19/12/2026 14:50:54 |
| Duración | 0.10 s |
| **Estado** | **PASSED** |

## Diseño del caso

- **Precondición:** un visitante sin cuenta
- **Pasos:** se registra con contraseña "Blz2026clave" y celular "9876543210"
- **Resultado esperado:** el sistema responde 422 CELULAR_INVALIDO (10 dígitos)

## Resultado obtenido

| # | Verificación | Resultado | Obtenido |
|---|---|---|---|
| 1 | Responde 422 CELULAR_INVALIDO | ✅ Cumple | 422 CELULAR_INVALIDO |

**Notas:** Contraseña de 12 caracteres; celular de 10 dígitos

## Registro de ejecución


**1. Visitante → `POST /api/registro` → 422**


Petición:
```json
{
 "nombres": "Rosa",
 "apellidos": "Díaz Quispe",
 "correo": "tc-008@correo.test",
 "celular": "9876543210",
 "contrasena": "***",
 "consentimiento": true
}
```
Respuesta:
```json
{
 "codigo": "CELULAR_INVALIDO",
 "mensaje": "El celular debe tener 9 dígitos y empezar con 9.",
 "campo": "celular"
}
```
