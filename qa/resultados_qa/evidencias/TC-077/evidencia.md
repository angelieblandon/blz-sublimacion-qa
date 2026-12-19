# TC-077 — Fronteras de la cantidad y del descuento (polo de S/ 35.00) [cantidad=49]

| Campo | Valor |
|---|---|
| Historia | HU-010 |
| Riesgo | R-01 (P1) |
| Técnica | BVA |
| Tipo de ejecución | API |
| Fecha de ejecución | 19/12/2026 14:50:27 |
| Duración | 0.13 s |
| **Estado** | **PASSED** |

## Diseño del caso

- **Precondición:** —
- **Pasos:** se cotizan 49 polos
- **Resultado esperado:** responde 200 con unitario 31.50 y total 1543.50

## Resultado obtenido

| # | Verificación | Resultado | Obtenido |
|---|---|---|---|
| 1 | Responde 200 con unitario 31.50 y total 1543.50 | ✅ Cumple | 200 31.50 1543.50 |

## Registro de ejecución


**1. Visitante → `POST /api/cotizar` → 200**


Petición:
```json
{
 "variante_id": 2,
 "cantidad": 49
}
```
Respuesta:
```json
{
 "variante_id": 2,
 "cantidad": 49,
 "precio_base": "35.00",
 "descuento_pct": 10,
 "unitario": "31.50",
 "descuento": "171.50",
 "total": "1543.50"
}
```
