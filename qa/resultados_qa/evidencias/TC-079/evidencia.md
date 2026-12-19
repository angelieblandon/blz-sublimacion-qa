# TC-079 — Fronteras de la cantidad y del descuento (polo de S/ 35.00) [cantidad=200]

| Campo | Valor |
|---|---|
| Historia | HU-010 |
| Riesgo | R-01 (P1) |
| Técnica | BVA |
| Tipo de ejecución | API |
| Fecha de ejecución | 19/12/2026 14:50:27 |
| Duración | 0.12 s |
| **Estado** | **PASSED** |

## Diseño del caso

- **Precondición:** —
- **Pasos:** se cotizan 200 polos
- **Resultado esperado:** responde 200 con unitario 29.75 y total 5950.00

## Resultado obtenido

| # | Verificación | Resultado | Obtenido |
|---|---|---|---|
| 1 | Responde 200 con unitario 29.75 y total 5950.00 | ✅ Cumple | 200 29.75 5950.00 |

## Registro de ejecución


**1. Visitante → `POST /api/cotizar` → 200**


Petición:
```json
{
 "variante_id": 2,
 "cantidad": 200
}
```
Respuesta:
```json
{
 "variante_id": 2,
 "cantidad": 200,
 "precio_base": "35.00",
 "descuento_pct": 15,
 "unitario": "29.75",
 "descuento": "1050.00",
 "total": "5950.00"
}
```
