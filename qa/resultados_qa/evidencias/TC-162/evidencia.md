# TC-162 — Avances permitidos [desde=Entregado, hacia=Listo para entrega]

| Campo | Valor |
|---|---|
| Historia | HU-020 |
| Riesgo | R-04 (P1) |
| Técnica | TE |
| Tipo de ejecución | API |
| Fecha de ejecución | 19/12/2026 14:50:43 |
| Duración | 0.21 s |
| **Estado** | **PASSED** |

## Diseño del caso

- **Precondición:** un pedido en "Entregado"
- **Pasos:** la administradora intenta pasarlo a "Listo para entrega"
- **Resultado esperado:** responde 409 ESTADO_NO_PERMITE_AVANCE

## Resultado obtenido

| # | Verificación | Resultado | Obtenido |
|---|---|---|---|
| 1 | Responde 409 ESTADO_NO_PERMITE_AVANCE | ✅ Cumple | 409 ESTADO_NO_PERMITE_AVANCE |

## Registro de ejecución

- 🔧 *Preparación:* Pedido BLZ-2026-000001 confirmado (12 Taza blanca; total S/ 237.60)
- 🔧 *Preparación:* Pago total registrado para BLZ-2026-000001 (S/ 237.60)
- 🔧 *Preparación:* Administradora validó el pago total de BLZ-2026-000001
- 🔧 *Preparación:* Administradora: aprobar en BLZ-2026-000001
- 🔧 *Preparación:* Administradora: avanzar en BLZ-2026-000001
- 🔧 *Preparación:* Administradora: avanzar en BLZ-2026-000001

**1. Administradora → `POST /api/admin/pedidos/BLZ-2026-000001/avanzar` → 409**


Petición:
```json
{
 "hacia": "Listo para entrega",
 "version": 6
}
```
Respuesta:
```json
{
 "codigo": "ESTADO_NO_PERMITE_AVANCE",
 "mensaje": "Ese cambio de estado no está permitido.",
 "estado_actual": "Entregado"
}
```
