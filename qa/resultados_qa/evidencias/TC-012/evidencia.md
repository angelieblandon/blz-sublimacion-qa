# TC-012 — Registro sin consentimiento

| Campo | Valor |
|---|---|
| Historia | HU-001 |
| Riesgo | R-06 (P2) |
| Técnica | EG |
| Tipo de ejecución | API |
| Fecha de ejecución | 19/12/2026 14:50:55 |
| Duración | 0.10 s |
| **Estado** | **PASSED** |

## Diseño del caso

- **Precondición:** un visitante sin cuenta
- **Pasos:** envía el registro sin aceptar el tratamiento de datos
- **Resultado esperado:** el sistema responde 422 CONSENTIMIENTO_REQUERIDO

## Resultado obtenido

| # | Verificación | Resultado | Obtenido |
|---|---|---|---|
| 1 | Responde 422 CONSENTIMIENTO_REQUERIDO | ✅ Cumple | 422 CONSENTIMIENTO_REQUERIDO |

## Registro de ejecución


**1. Visitante → `POST /api/registro` → 422**


Petición:
```json
{
 "nombres": "Rosa",
 "apellidos": "Díaz Quispe",
 "correo": "nueva@correo.test",
 "celular": "987654321",
 "contrasena": "***",
 "consentimiento": false
}
```
Respuesta:
```json
{
 "codigo": "CONSENTIMIENTO_REQUERIDO",
 "mensaje": "Debes aceptar el tratamiento de tus datos personales.",
 "campo": "consentimiento"
}
```
