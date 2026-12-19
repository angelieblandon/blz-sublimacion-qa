# TC-082 — Precio manipulado desde el navegador

| Campo | Valor |
|---|---|
| Historia | HU-010 |
| Riesgo | R-01 (P1) |
| Técnica | SEC |
| Tipo de ejecución | API |
| Fecha de ejecución | 19/12/2026 14:50:28 |
| Duración | 0.16 s |
| **Estado** | **PASSED** |

## Diseño del caso

- **Precondición:** —
- **Pasos:** se envía una cotización de 12 polos con "precio_unitario": 1.00 en el cuerpo
- **Resultado esperado:** el servidor ignora ese valor y responde unitario 31.50 y total 378.00

## Resultado obtenido

| # | Verificación | Resultado | Obtenido |
|---|---|---|---|
| 1 | El servidor ignora "precio_unitario": 1.00 y responde unitario 31.50 y total 378.00 | ✅ Cumple | {"variante_id": 2, "cantidad": 12, "precio_base": "35.00", "descuento_pct": 10, "unitario": "31.50", "descuento": "42.00", "total": "378.00"} |

## Registro de ejecución


**1. Visitante → `POST /api/cotizar` → 200**


Petición:
```json
{
 "variante_id": 2,
 "cantidad": 12,
 "precio_unitario": 1.0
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
