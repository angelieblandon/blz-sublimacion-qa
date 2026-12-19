# TC-032 — Respuestas por rol y por dueño del recurso [quien=el cliente Carlos, recurso=el pedido inexistente "BLZ-2026-999999"]

| Campo | Valor |
|---|---|
| Historia | HU-004 |
| Riesgo | R-03 (P1) |
| Técnica | TD |
| Tipo de ejecución | API |
| Fecha de ejecución | 19/12/2026 14:50:48 |
| Duración | 0.23 s |
| **Estado** | **PASSED** |

## Diseño del caso

- **Precondición:** el cliente Carlos
- **Pasos:** pide el pedido inexistente "BLZ-2026-999999"
- **Resultado esperado:** responde 404 NO_ENCONTRADO

## Resultado obtenido

| # | Verificación | Resultado | Obtenido |
|---|---|---|---|
| 1 | Responde 404 NO_ENCONTRADO | ✅ Cumple | 404 NO_ENCONTRADO |

## Registro de ejecución

- 🔧 *Preparación:* Pedido BLZ-2026-000001 confirmado (2 Taza blanca; total S/ 44.00)
- 🔧 *Preparación:* Pago total registrado para BLZ-2026-000001 (S/ 44.00)

**1. Carlos (cliente) → `GET /api/pedidos/BLZ-2026-999999` → 404**

Respuesta:
```json
{
 "codigo": "NO_ENCONTRADO",
 "mensaje": "Pedido no encontrado."
}
```
