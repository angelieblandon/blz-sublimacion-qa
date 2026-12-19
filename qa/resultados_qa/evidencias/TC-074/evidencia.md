# TC-074 — Fronteras de la cantidad y del descuento (polo de S/ 35.00) [cantidad=1]

| Campo | Valor |
|---|---|
| Historia | HU-010 |
| Riesgo | R-01 (P1) |
| Técnica | BVA |
| Tipo de ejecución | API |
| Fecha de ejecución | 19/12/2026 14:50:26 |
| Duración | 0.12 s |
| **Estado** | **PASSED** |

## Diseño del caso

- **Precondición:** —
- **Pasos:** se cotizan 1 polos
- **Resultado esperado:** responde 200 con unitario 35.00 y total 35.00

## Resultado obtenido

| # | Verificación | Resultado | Obtenido |
|---|---|---|---|
| 1 | Responde 200 con unitario 35.00 y total 35.00 | ✅ Cumple | 200 35.00 35.00 |

## Registro de ejecución


**1. Visitante → `POST /api/cotizar` → 200**


Petición:
```json
{
 "variante_id": 2,
 "cantidad": 1
}
```
Respuesta:
```json
{
 "variante_id": 2,
 "cantidad": 1,
 "precio_base": "35.00",
 "descuento_pct": 0,
 "unitario": "35.00",
 "descuento": "0.00",
 "total": "35.00"
}
```
