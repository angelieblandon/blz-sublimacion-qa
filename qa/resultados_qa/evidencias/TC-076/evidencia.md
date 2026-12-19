# TC-076 — Fronteras de la cantidad y del descuento (polo de S/ 35.00) [cantidad=12]

| Campo | Valor |
|---|---|
| Historia | HU-010 |
| Riesgo | R-01 (P1) |
| Técnica | BVA |
| Tipo de ejecución | API |
| Fecha de ejecución | 19/12/2026 14:50:27 |
| Duración | 0.11 s |
| **Estado** | **PASSED** |

## Diseño del caso

- **Precondición:** —
- **Pasos:** se cotizan 12 polos
- **Resultado esperado:** responde 200 con unitario 31.50 y total 378.00

## Resultado obtenido

| # | Verificación | Resultado | Obtenido |
|---|---|---|---|
| 1 | Responde 200 con unitario 31.50 y total 378.00 | ✅ Cumple | 200 31.50 378.00 |

## Registro de ejecución


**1. Visitante → `POST /api/cotizar` → 200**


Petición:
```json
{
 "variante_id": 2,
 "cantidad": 12
}
```
Respuesta:
```json
{
 "variante_id": 2,
 "cantidad": 12,
 "precio_base": "35.00",
 "descuento_pct": 10,
 "unitario": "31.50",
 "descuento": "42.00",
 "total": "378.00"
}
```
