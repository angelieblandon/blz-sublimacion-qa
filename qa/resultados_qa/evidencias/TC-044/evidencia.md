# TC-044 — Fronteras del precio [precio=9999.99]

| Campo | Valor |
|---|---|
| Historia | HU-006 |
| Riesgo | R-08 (P2) |
| Técnica | BVA |
| Tipo de ejecución | API |
| Fecha de ejecución | 19/12/2026 14:51:00 |
| Duración | 0.15 s |
| **Estado** | **PASSED** |

## Diseño del caso

- **Precondición:** —
- **Pasos:** la administradora guarda una variante con precio 9999.99
- **Resultado esperado:** responde 200

## Resultado obtenido

| # | Verificación | Resultado | Obtenido |
|---|---|---|---|
| 1 | Responde 200 | ✅ Cumple | 200  |

## Registro de ejecución


**1. Administradora → `PATCH /api/admin/variantes/19` → 200**


Petición:
```json
{
 "precio": "9999.99"
}
```
Respuesta:
```json
{
 "id": 19,
 "precio": "9999.99",
 "activo": true
}
```
