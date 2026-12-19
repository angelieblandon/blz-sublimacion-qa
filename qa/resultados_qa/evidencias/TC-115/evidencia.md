# TC-115 — Estados en los que se puede cancelar [estado=Entregado]

| Campo | Valor |
|---|---|
| Historia | HU-014 |
| Riesgo | R-04 (P1) |
| Técnica | TE |
| Tipo de ejecución | API |
| Fecha de ejecución | 19/12/2026 14:50:37 |
| Duración | 0.20 s |
| **Estado** | **PASSED** |

## Diseño del caso

- **Precondición:** el pedido de Rosa en "Entregado"
- **Pasos:** Rosa intenta cancelarlo
- **Resultado esperado:** responde 409 ESTADO_NO_PERMITE_CANCELAR y el reembolso queda "—"

## Resultado obtenido

| # | Verificación | Resultado | Obtenido |
|---|---|---|---|
| 1 | Responde 409 ESTADO_NO_PERMITE_CANCELAR | ✅ Cumple | 409 ESTADO_NO_PERMITE_CANCELAR |

## Registro de ejecución

- 🔧 *Preparación:* Pedido BLZ-2026-000001 confirmado (12 Taza blanca; total S/ 237.60)
- 🔧 *Preparación:* Pago total registrado para BLZ-2026-000001 (S/ 237.60)
- 🔧 *Preparación:* Administradora validó el pago total de BLZ-2026-000001
- 🔧 *Preparación:* Administradora: aprobar en BLZ-2026-000001
- 🔧 *Preparación:* Administradora: avanzar en BLZ-2026-000001
- 🔧 *Preparación:* Administradora: avanzar en BLZ-2026-000001

**1. Rosa (clienta) → `POST /api/pedidos/BLZ-2026-000001/cancelar` → 409**


Petición:
```json
{
 "motivo": "Ya no lo necesito"
}
```
Respuesta:
```json
{
 "codigo": "ESTADO_NO_PERMITE_CANCELAR",
 "mensaje": "Este pedido ya no se puede cancelar.",
 "estado_actual": "Entregado"
}
```
