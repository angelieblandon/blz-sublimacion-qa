# TC-185 — Fronteras del costo [costo=-0.01]

| Campo | Valor |
|---|---|
| Historia | HU-024 |
| Riesgo | R-08 (P2) |
| Técnica | BVA |
| Tipo de ejecución | API |
| Fecha de ejecución | 19/12/2026 14:51:01 |
| Duración | 0.12 s |
| **Estado** | **PASSED** |

## Diseño del caso

- **Precondición:** —
- **Pasos:** la administradora guarda una zona con costo -0.01
- **Resultado esperado:** responde 422 COSTO_INVALIDO

## Resultado obtenido

| # | Verificación | Resultado | Obtenido |
|---|---|---|---|
| 1 | Responde 422 COSTO_INVALIDO | ✅ Cumple | 422 COSTO_INVALIDO |

## Registro de ejecución


**1. Administradora → `PATCH /api/admin/zonas/1` → 422**


Petición:
```json
{
 "costo": "-0.01"
}
```
Respuesta:
```json
{
 "codigo": "COSTO_INVALIDO",
 "mensaje": "Ingresa un monto de 0.00 a 100.00 con hasta 2 decimales.",
 "campo": "costo"
}
```
