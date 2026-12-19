# TC-009 — Fronteras de la contraseña y del celular [contrasena=Blz2026clave, celular=887654321]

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
- **Pasos:** se registra con contraseña "Blz2026clave" y celular "887654321"
- **Resultado esperado:** el sistema responde 422 CELULAR_INVALIDO (no empieza en 9)

## Resultado obtenido

| # | Verificación | Resultado | Obtenido |
|---|---|---|---|
| 1 | Responde 422 CELULAR_INVALIDO | ✅ Cumple | 422 CELULAR_INVALIDO |

**Notas:** Contraseña de 12 caracteres; celular de 9 dígitos

## Registro de ejecución


**1. Visitante → `POST /api/registro` → 422**


Petición:
```json
{
 "nombres": "Rosa",
 "apellidos": "Díaz Quispe",
 "correo": "tc-009@correo.test",
 "celular": "887654321",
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
