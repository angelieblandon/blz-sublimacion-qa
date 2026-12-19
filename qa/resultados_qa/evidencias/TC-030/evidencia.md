# TC-030 — Respuestas por rol y por dueño del recurso [quien=la clienta Rosa, recurso=validar un pago]

| Campo | Valor |
|---|---|
| Historia | HU-004 |
| Riesgo | R-03 (P1) |
| Técnica | TD |
| Tipo de ejecución | API |
| Fecha de ejecución | 19/12/2026 14:50:48 |
| Duración | 0.20 s |
| **Estado** | **PASSED** |

## Diseño del caso

- **Precondición:** la clienta Rosa
- **Pasos:** pide validar un pago
- **Resultado esperado:** responde 403 SIN_PERMISO

## Resultado obtenido

| # | Verificación | Resultado | Obtenido |
|---|---|---|---|
| 1 | Responde 403 SIN_PERMISO | ✅ Cumple | 403 SIN_PERMISO |

## Registro de ejecución

- 🔧 *Preparación:* Pedido BLZ-2026-000001 confirmado (2 Taza blanca; total S/ 44.00)
- 🔧 *Preparación:* Pago total registrado para BLZ-2026-000001 (S/ 44.00)

**1. Rosa (clienta) → `POST /api/admin/pagos/1/validar` → 403**


Petición:
```json
{}
```
Respuesta:
```json
{
 "codigo": "SIN_PERMISO",
 "mensaje": "No tienes permiso para esta operación."
}
```
