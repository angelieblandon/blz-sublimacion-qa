# TC-126 — Comprobante reutilizado y pedido no pagable

| Campo | Valor |
|---|---|
| Historia | HU-015 |
| Riesgo | R-02 (P1) |
| Técnica | SEC |
| Tipo de ejecución | API |
| Fecha de ejecución | 19/12/2026 14:50:32 |
| Duración | 0.24 s |
| **Estado** | **PASSED** |

## Diseño del caso

- **Precondición:** existe un pago Yape no rechazado con operación "YP84512309"
- **Pasos:** 1) Carlos registra un pago Yape con la operación "YP84512309" 2) Rosa intenta pagar un pedido "Cancelado"
- **Resultado esperado:** 1) responde 409 OPERACION_DUPLICADA 2) responde 409 ESTADO_NO_PERMITE_PAGO

## Resultado obtenido

| # | Verificación | Resultado | Obtenido |
|---|---|---|---|
| 1 | Carlos con la operación "YP84512309" recibe 409 OPERACION_DUPLICADA | ✅ Cumple | 409 OPERACION_DUPLICADA |
| 2 | Rosa no puede pagar un pedido "Cancelado": 409 ESTADO_NO_PERMITE_PAGO | ✅ Cumple | 409 ESTADO_NO_PERMITE_PAGO |

## Registro de ejecución

- 🔧 *Preparación:* Pedido BLZ-2026-000001 confirmado (2 Taza blanca; total S/ 44.00)
- 🔧 *Preparación:* Pago total registrado para BLZ-2026-000001 (S/ 44.00)
- 🔧 *Preparación:* Pedido BLZ-2026-000002 confirmado (2 Taza blanca; total S/ 44.00)

**1. Carlos (cliente) → `POST /api/pedidos/BLZ-2026-000002/pagos` → 409**


Petición:
```json
{
 "tipo": "total",
 "medio": "Yape",
 "operacion": "YP84512309",
 "comprobante_id": 4
}
```
Respuesta:
```json
{
 "codigo": "OPERACION_DUPLICADA",
 "mensaje": "Ese número de operación ya fue registrado.",
 "campo": "operacion"
}
```
- 🔧 *Preparación:* Pedido BLZ-2026-000003 confirmado (1 Taza blanca; total S/ 22.00)

**2. Rosa (clienta) → `POST /api/pedidos/BLZ-2026-000003/pagos` → 409**


Petición:
```json
{
 "tipo": "total",
 "medio": "Yape",
 "operacion": "YP497420001",
 "comprobante_id": 6
}
```
Respuesta:
```json
{
 "codigo": "ESTADO_NO_PERMITE_PAGO",
 "mensaje": "Este pedido no admite un pago en su estado actual.",
 "estado_actual": "Cancelado"
}
```
