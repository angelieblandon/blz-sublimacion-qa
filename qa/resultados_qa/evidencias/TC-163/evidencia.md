# TC-163 — Cliente que intenta avanzar su pedido

| Campo | Valor |
|---|---|
| Historia | HU-020 |
| Riesgo | R-04 (P1) |
| Técnica | SEC |
| Tipo de ejecución | API |
| Fecha de ejecución | 19/12/2026 14:50:43 |
| Duración | 0.21 s |
| **Estado** | **PASSED** |

## Diseño del caso

- **Precondición:** —
- **Pasos:** Rosa envía la petición de avanzar su pedido a "Entregado"
- **Resultado esperado:** responde 403 SIN_PERMISO

## Resultado obtenido

| # | Verificación | Resultado | Obtenido |
|---|---|---|---|
| 1 | Responde 403 SIN_PERMISO | ✅ Cumple | 403 SIN_PERMISO |

## Registro de ejecución

- 🔧 *Preparación:* Pedido BLZ-2026-000001 confirmado (12 Taza blanca; total S/ 237.60)
- 🔧 *Preparación:* Pago total registrado para BLZ-2026-000001 (S/ 237.60)
- 🔧 *Preparación:* Administradora validó el pago total de BLZ-2026-000001
- 🔧 *Preparación:* Administradora: aprobar en BLZ-2026-000001
- 🔧 *Preparación:* Administradora: avanzar en BLZ-2026-000001

**1. Rosa (clienta) → `POST /api/admin/pedidos/BLZ-2026-000001/avanzar` → 403**


Petición:
```json
{
 "hacia": "Entregado"
}
```
Respuesta:
```json
{
 "codigo": "SIN_PERMISO",
 "mensaje": "No tienes permiso para esta operación."
}
```
