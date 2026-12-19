# TC-187 — Fronteras del costo [costo=100.00]

| Campo | Valor |
|---|---|
| Historia | HU-024 |
| Riesgo | R-08 (P2) |
| Técnica | BVA |
| Tipo de ejecución | API |
| Fecha de ejecución | 19/12/2026 14:51:02 |
| Duración | 0.14 s |
| **Estado** | **PASSED** |

## Diseño del caso

- **Precondición:** —
- **Pasos:** la administradora guarda una zona con costo 100.00
- **Resultado esperado:** responde 200

## Resultado obtenido

| # | Verificación | Resultado | Obtenido |
|---|---|---|---|
| 1 | Responde 200 | ✅ Cumple | 200  |

## Registro de ejecución


**1. Administradora → `PATCH /api/admin/zonas/1` → 200**


Petición:
```json
{
 "costo": "100.00"
}
```
Respuesta:
```json
{
 "id": 1,
 "nombre": "Zona 1",
 "costo": "100.00",
 "activo": true,
 "distritos": [
  "Breña",
  "Jesús María",
  "Lima",
  "Lince",
  "Magdalena del Mar",
  "Pueblo Libre",
  "San Miguel"
 ]
}
```
