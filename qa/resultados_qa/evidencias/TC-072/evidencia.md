# TC-072 — Cotizar 20 polos

| Campo | Valor |
|---|---|
| Historia | HU-010 |
| Riesgo | R-01 (P1) |
| Técnica | EP |
| Tipo de ejecución | API |
| Fecha de ejecución | 19/12/2026 14:50:26 |
| Duración | 0.15 s |
| **Estado** | **PASSED** |

## Diseño del caso

- **Precondición:** —
- **Pasos:** un visitante cotiza 20 polos blancos M
- **Resultado esperado:** ve precio unitario S/ 31.50, descuento 10 % y total S/ 630.00

## Resultado obtenido

| # | Verificación | Resultado | Obtenido |
|---|---|---|---|
| 1 | Unitario S/ 31.50, descuento 10 % y total S/ 630.00 | ✅ Cumple | {"variante_id": 2, "cantidad": 20, "precio_base": "35.00", "descuento_pct": 10, "unitario": "31.50", "descuento": "70.00", "total": "630.00"} |

## Registro de ejecución


**1. Visitante → `POST /api/cotizar` → 200**


Petición:
```json
{
 "variante_id": 2,
 "cantidad": 20
}
```
Respuesta:
```json
{
 "variante_id": 2,
 "cantidad": 20,
 "precio_base": "35.00",
 "descuento_pct": 10,
 "unitario": "31.50",
 "descuento": "70.00",
 "total": "630.00"
}
```
