# TC-156 — Pedido que ya no está observado

| Campo | Valor |
|---|---|
| Historia | HU-019 |
| Riesgo | R-04 (P1) |
| Técnica | EG |
| Tipo de ejecución | API |
| Fecha de ejecución | 19/12/2026 14:50:41 |
| Duración | 0.27 s |
| **Estado** | **PASSED** |

## Diseño del caso

- **Precondición:** la administradora canceló el pedido observado
- **Pasos:** Rosa intenta reenviar su corrección
- **Resultado esperado:** responde 409 ESTADO_CAMBIO

## Resultado obtenido

| # | Verificación | Resultado | Obtenido |
|---|---|---|---|
| 1 | Responde 409 ESTADO_CAMBIO | ✅ Cumple | 409 ESTADO_CAMBIO |

## Registro de ejecución

- 🔧 *Preparación:* Pedido BLZ-2026-000001 confirmado (12 Taza blanca; total S/ 237.60)
- 🔧 *Preparación:* Pago total registrado para BLZ-2026-000001 (S/ 237.60)
- 🔧 *Preparación:* Administradora validó el pago total de BLZ-2026-000001
- 🔧 *Preparación:* Administradora: observar en BLZ-2026-000001
- 🔧 *Preparación:* Administradora: cancelar en BLZ-2026-000001

**1. Rosa (clienta) → `POST /api/pedidos/BLZ-2026-000001/correccion` → 409**


Petición:
```json
{
 "linea_id": 1,
 "archivo_id": 3
}
```
Respuesta:
```json
{
 "codigo": "ESTADO_CAMBIO",
 "mensaje": "El pedido ya no está observado. Recarga para ver su estado actual.",
 "estado_actual": "Cancelado"
}
```
